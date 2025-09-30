from django.db import models
class Empleado(models.Model):
    cedula = models.CharField(max_length=10, unique=True)
    nombres = models.CharField(max_length=100)
    apellidos = models.CharField(max_length=100)
    cargo = models.CharField(max_length=100, blank=True, null=True)
    sueldo = models.DecimalField(max_digits=10, decimal_places=2, default=0)

    def __str__(self):
        return f"{self.apellidos} {self.nombres} - {self.cedula}"


class Nomina(models.Model):
    aniomes = models.CharField(max_length=6, unique=True, help_text="Formato: YYYYMM")
    fecha_creacion = models.DateTimeField(auto_now_add=True)

    # Totales automáticos
    total_ingresos = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    total_descuentos = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    total_neto = models.DecimalField(max_digits=12, decimal_places=2, default=0)

    def recalcular_totales(self):
        detalles = self.detalles.all()
        self.total_ingresos = sum([d.total_ingresos for d in detalles])
        self.total_descuentos = sum([d.total_descuentos for d in detalles])
        self.total_neto = sum([d.neto for d in detalles])
        self.save()

    def __str__(self):
        return f"Nómina {self.aniomes}"


class NominaDetalle(models.Model):
    nomina = models.ForeignKey(Nomina, on_delete=models.CASCADE, related_name="detalles")
    empleado = models.ForeignKey(Empleado, on_delete=models.CASCADE)

    sueldo = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    bono = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    prestamo = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    iess = models.DecimalField(max_digits=10, decimal_places=2, default=0, editable=False)

    total_ingresos = models.DecimalField(max_digits=12, decimal_places=2, default=0, editable=False)
    total_descuentos = models.DecimalField(max_digits=12, decimal_places=2, default=0, editable=False)
    neto = models.DecimalField(max_digits=12, decimal_places=2, default=0, editable=False)

    def save(self, *args, **kwargs):
        # Calcular valores automáticos antes de guardar
        self.iess = self.sueldo * 0.0945
        self.total_ingresos = self.sueldo + self.bono
        self.total_descuentos = self.iess + self.prestamo
        self.neto = self.total_ingresos - self.total_descuentos

        super().save(*args, **kwargs)

        # Recalcular totales de la nómina
        self.nomina.recalcular_totales()

    def __str__(self):
        return f"{self.empleado} - Nómina {self.nomina.aniomes}"

