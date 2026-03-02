from django.db import models
from django.core.validators import RegexValidator
from django.utils import timezone

class Contact(models.Model):
    """Aloqa uchun model"""
    SERVICE_CHOICES = [
        ('web', 'Veb dasturlash'),
        ('mobile', 'Mobil ilova'),
        ('crm', 'CRM tizim'),
        ('bot', 'Telegram bot'),
        ('other', 'Boshqa'),
    ]
    
    name = models.CharField(max_length=100, verbose_name="Ism")
    email = models.EmailField(verbose_name="Email")
    phone = models.CharField(
        max_length=20, 
        verbose_name="Telefon",
        validators=[RegexValidator(r'^\+?998?\d{9}$', 'To\'g\'ri telefon raqam kiriting')]
    )
    service = models.CharField(max_length=20, choices=SERVICE_CHOICES, verbose_name="Xizmat turi")
    message = models.TextField(verbose_name="Xabar")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Yuborilgan vaqt")
    is_read = models.BooleanField(default=False, verbose_name="O'qildi")
    
    class Meta:
        verbose_name = "Aloqa"
        verbose_name_plural = "Aloqalar"
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.name} - {self.created_at.strftime('%d.%m.%Y %H:%M')}"

class OfficeInfo(models.Model):
    """Saytdagi aloqa blokini boshqarish uchun ofis ma'lumotlari"""
    office_name = models.CharField(max_length=120, verbose_name="Ofis nomi", default="Ofisimiz")
    address = models.CharField(max_length=255, verbose_name="Manzil")
    coverage_text = models.CharField(
        max_length=255,
        blank=True,
        verbose_name="Qo'shimcha matn",
        help_text="Masalan: Butun O'zbekiston bo'ylab xizmat",
    )

    phone_primary = models.CharField(max_length=30, verbose_name="Asosiy telefon")
    phone_secondary = models.CharField(max_length=30, blank=True, verbose_name="Qo'shimcha telefon")

    email_primary = models.EmailField(verbose_name="Asosiy email")
    email_secondary = models.EmailField(blank=True, verbose_name="Qo'shimcha email")

    work_hours_weekdays = models.CharField(max_length=120, verbose_name="Ish vaqti (ish kunlari)")
    work_hours_weekend = models.CharField(
        max_length=120,
        blank=True,
        verbose_name="Ish vaqti (shanba/yakshanba)",
    )

    is_active = models.BooleanField(default=True, verbose_name="Saytda ko'rsatish")
    order = models.PositiveIntegerField(default=1, verbose_name="Tartib")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Ofis ma'lumoti"
        verbose_name_plural = "Ofis ma'lumotlari"
        ordering = ['order', 'id']

    def __str__(self):
        return self.office_name

class Portfolio(models.Model):
    """Portfolio loyihalari uchun model"""
    CATEGORY_CHOICES = [
        ('web', 'Veb dasturlash'),
        ('mobile', 'Mobil ilova'),
        ('crm', 'CRM'),
        ('bot', 'Telegram Bot'),
        ('other', 'Boshqa'),
    ]
    
    title = models.CharField(max_length=200, verbose_name="Loyiha nomi")
    description = models.TextField(verbose_name="Qisqa tavsif", blank=True, null=True)
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES, verbose_name="Kategoriya")
    category_display = models.CharField(max_length=100, verbose_name="Kategoriya (display)", blank=True)
    client = models.CharField(max_length=200, verbose_name="Mijoz", blank=True,null=True)
    year = models.IntegerField(verbose_name="Yil", default=timezone.now().year, blank=True, null=True)
    technologies = models.CharField(max_length=300, verbose_name="Texnologiyalar", help_text="Vergul bilan ajrating", blank=True, null=True)
    
    # Rasmlar
    main_image = models.ImageField(upload_to='portfolio/', verbose_name="Asosiy rasm")
    image_1 = models.ImageField(upload_to='portfolio/', verbose_name="Rasm 1", blank=True, null=True)
    image_2 = models.ImageField(upload_to='portfolio/', verbose_name="Rasm 2", blank=True, null=True)
    image_3 = models.ImageField(upload_to='portfolio/', verbose_name="Rasm 3", blank=True, null=True)
    
    # Havolalar
    live_url = models.URLField(verbose_name="Sayt URL", blank=True)
    github_url = models.URLField(verbose_name="GitHub URL", blank=True)
    
    is_active = models.BooleanField(default=True, verbose_name="Saytda ko'rsatish")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = "Portfolio"
        verbose_name_plural = "Portfoliolar"
        ordering = ['-year', '-created_at']
    
    def __str__(self):
        return self.title
    
    def get_technologies_list(self):
        return [tech.strip() for tech in self.technologies.split(',') if tech.strip()]
    
    def save(self, *args, **kwargs):
        # Kategoriya display nomini saqlash
        category_dict = dict(self.CATEGORY_CHOICES)
        self.category_display = category_dict.get(self.category, self.category)
        super().save(*args, **kwargs)
