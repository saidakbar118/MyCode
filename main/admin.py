from django.contrib import admin
from django.utils.html import format_html
from .models import Contact, OfficeInfo, Portfolio

@admin.register(Contact)
class ContactAdmin(admin.ModelAdmin):
    list_display = ['name', 'email', 'phone', 'service', 'created_at', 'is_read']
    list_filter = ['service', 'is_read', 'created_at']
    search_fields = ['name', 'email', 'phone', 'message']
    readonly_fields = ['created_at']
    actions = ['mark_as_read']
    
    def mark_as_read(self, request, queryset):
        queryset.update(is_read=True)
    mark_as_read.short_description = "O'qilgan deb belgilash"

@admin.register(OfficeInfo)
class OfficeInfoAdmin(admin.ModelAdmin):
    list_display = ['office_name', 'phone_primary', 'email_primary', 'is_active', 'order']
    list_filter = ['is_active']
    search_fields = ['office_name', 'address', 'phone_primary', 'email_primary']
    list_editable = ['is_active', 'order']
    ordering = ['order', 'id']
    readonly_fields = ['created_at', 'updated_at']

    fieldsets = (
        ('Ofis', {
            'fields': ('office_name', 'address', 'coverage_text', 'order', 'is_active')
        }),
        ('Aloqa', {
            'fields': ('phone_primary', 'phone_secondary', 'email_primary', 'email_secondary')
        }),
        ('Ish vaqti', {
            'fields': ('work_hours_weekdays', 'work_hours_weekend')
        }),
        ('Texnik', {
            'fields': ('created_at', 'updated_at')
        }),
    )

@admin.register(Portfolio)
class PortfolioAdmin(admin.ModelAdmin):
    list_display = ['title', 'category', 'client', 'year', 'is_active', 'image_preview']
    list_filter = ['category', 'year', 'is_active']
    search_fields = ['title', 'description', 'client', 'technologies']
    readonly_fields = ['created_at', 'updated_at', 'image_preview']
    
    fieldsets = (
        ('Asosiy ma\'lumotlar', {
            'fields': ('title', 'description', 'category', 'client', 'year', 'technologies')
        }),
        ('Rasmlar', {
            'fields': ('main_image', 'image_1', 'image_2', 'image_3', 'image_preview')
        }),
        ('Havolalar', {
            'fields': ('live_url', 'github_url')
        }),
        ('Holat', {
            'fields': ('is_active', 'created_at', 'updated_at')
        }),
    )
    
    def image_preview(self, obj):
        if obj.main_image:
            return format_html('<img src="{}" style="width: 100px; height: auto;" />', obj.main_image.url)
        return "Rasm yo'q"
    image_preview.short_description = "Rasm"
