from django.contrib import admin
from .models import Product, Order


# ── Product Admin (hore ayaad u lahayd, wax ka beddelna) ──────────────
@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display    = ['name', 'price', 'stock', 'created_at']
    search_fields   = ['name', 'description']
    list_filter     = ['created_at']
    list_editable   = ['price', 'stock']
    fieldsets = (
        ('Macluumaadka Asaasiga', {
            'fields': ('name', 'description', 'image')
        }),
        ('Qiimaha & Kaydka', {
            'fields': ('price', 'stock')
        }),
    )


# ── Order Admin (cusub) ────────────────────────────────────────────────
@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):

    # Tiirarrada ka muuqda liiska dalabyada
    list_display  = [
        'id', 'customer_name', 'phone',
        'product', 'quantity', 'total_price',
        'status', 'created_at'
    ]

    # Shaandhaha dhinaca midig
    list_filter   = ['status', 'created_at']

    # Raadinta magaca macmiilka ama telefoonka
    search_fields = ['customer_name', 'phone', 'email']

    # Xaaladda toos looga beddeli karo liiska — aad bay u fududahay!
    list_editable = ['status']

    # Goobaha akhrinta kaliya (waa auto-xisaabiya)
    readonly_fields = ['total_price', 'created_at']

    # Sida foomka dalabka u kala qaybsanaan doonto
    fieldsets = (
        ('Macluumaadka Macmiilka', {
            'fields': ('customer_name', 'phone', 'address', 'email')
        }),
        ('Faahfaahinta Dalabka', {
            'fields': ('product', 'quantity', 'total_price')
        }),
        ('Xaaladda & Waqtiga', {
            'fields': ('status', 'created_at')
        }),
    )