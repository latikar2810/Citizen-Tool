from django.contrib import admin
from .models import Category, Issue, IssueImage


class IssueImageInline(admin.TabularInline):
    model = IssueImage
    extra = 0


@admin.register(Issue)
class IssueAdmin(admin.ModelAdmin):
    list_display = (
        'title',
        'category',
        'status',
        'reported_by',
        'resolved_by',
        'user_approved',
        'created_at'
    )

    list_filter = (
        'status',
        'user_approved',
        'category'
    )

    search_fields = (
        'title',
        'description',
        'location'
    )

    readonly_fields = (
        'reported_by',
        'created_at',
        'resolved_at'
    )

    inlines = [IssueImageInline]

    fieldsets = (
        ('Issue Details', {
            'fields': (
                'title',
                'description',
                'category',
                'image',
                'location',
                'latitude',
                'longitude',
                'reported_by',
                'created_at'
            )
        }),
        ('Resolution (Authority Only)', {
            'fields': (
                'status',
                'resolution_image',
                'resolved_by',
                'resolved_at'
            )
        }),
        ('User Approval', {
            'fields': (
                'user_approved',
            )
        }),
    )


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'type')


@admin.register(IssueImage)
class IssueImageAdmin(admin.ModelAdmin):
    list_display = ('issue', 'uploaded_at')