"""Role-based dashboards for Admin, Authority, and Citizen users."""
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from issues.models import Issue
from accounts.utils import is_admin, is_authority, is_citizen, get_user_role, get_issues_for_authority


def _get_issue_stats(queryset=None):
    """Issue stats; if queryset is given (e.g. for an authority), stats are filtered."""
    qs = queryset if queryset is not None else Issue.objects.all()
    return {
        'total': qs.count(),
        'pending': qs.filter(status='Pending').count(),
        'in_progress': qs.filter(status='In Progress').count(),
        'resolved': qs.filter(status='Resolved').count(),
    }


@login_required
def role_dashboard(request):
    """Redirect to the appropriate dashboard based on user role."""
    if is_admin(request.user):
        return redirect('admin_dashboard')
    if is_authority(request.user):
        return redirect('authority_dashboard')
    return redirect('user_dashboard')


@login_required
def dashboard(request):
    """Legacy dashboard - redirects to role-specific dashboard."""
    return role_dashboard(request)


@login_required
def admin_dashboard(request):
    """Admin-only dashboard: full system oversight."""
    if not is_admin(request.user):
        return redirect('user_dashboard')

    stats = _get_issue_stats()
    recent_issues = Issue.objects.select_related('category', 'reported_by').order_by('-created_at')[:8]
    total_users = User.objects.count()

    # All issues that have been verified by a volunteer (with volunteer details)
    verified_issues = Issue.objects.filter(
        is_verified=True
    ).select_related('category', 'reported_by').order_by('-verified_at')

    return render(request, 'dashboards/admin_dashboard.html', {
        'stats': stats,
        'recent_issues': recent_issues,
        'total_users': total_users,
        'user_role': 'admin',
        'verified_issues': verified_issues,
    })


@login_required
def authority_dashboard(request):
    """Authority dashboard: manage and update issues (filtered by authority category)."""
    if not is_authority(request.user):
        return redirect('user_dashboard')

    # DevelopmentAuthority sees only Development; EnvironmentAuthority only Environment; Admin all
    base_issues = get_issues_for_authority(Issue.objects.all(), request.user)
    stats = _get_issue_stats(base_issues)
    pending_issues = get_issues_for_authority(
        Issue.objects.filter(status='Pending').select_related('category', 'reported_by').order_by('-created_at'),
        request.user
    )[:6]
    in_progress_issues = get_issues_for_authority(
        Issue.objects.filter(status='In Progress').select_related('category', 'reported_by').order_by('-created_at'),
        request.user
    )[:4]

    return render(request, 'dashboards/authority_dashboard.html', {
        'stats': stats,
        'pending_issues': pending_issues,
        'in_progress_issues': in_progress_issues,
        'user_role': 'authority',
    })


@login_required
def user_dashboard(request):
    """Citizen dashboard: my issues, report, browse."""
    if is_admin(request.user) or is_authority(request.user):
        return redirect('role_dashboard')

    my_issues = Issue.objects.filter(reported_by=request.user).select_related('category').order_by('-created_at')[:5]
    my_total = Issue.objects.filter(reported_by=request.user).count()
    my_pending = Issue.objects.filter(reported_by=request.user, status='Pending').count()
    my_resolved = Issue.objects.filter(reported_by=request.user, status='Resolved').count()

    return render(request, 'dashboards/user_dashboard.html', {
        'my_issues': my_issues,
        'my_total': my_total,
        'my_pending': my_pending,
        'my_resolved': my_resolved,
        'user_role': 'citizen',
    })
