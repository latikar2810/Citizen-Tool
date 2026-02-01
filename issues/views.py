from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.utils import timezone
from .models import Issue
from .forms import IssueForm
from django.contrib.auth.decorators import login_required
from .forms import AuthorityIssueUpdateForm as IssueStatusForm
from accounts.utils import is_authority, get_issues_for_authority, get_authority_category_types
# Create your views here.
@login_required
def issue_create(request):
    if request.method == 'POST':
        form = IssueForm(request.POST, request.FILES)
        if form.is_valid():
            issue = form.save(commit=False)
            issue.reported_by = request.user
            issue.save()
            messages.success(request, 'Issue reported successfully.')
            return redirect('user_dashboard')
    else:
        form = IssueForm()
    return render(request, 'issue_add.html', {'form': form})
@login_required
def issue_list(request):
    """Authority: all issues with update. Citizen: redirect to all_issues for browse."""
    user = request.user
    user_is_authority = is_authority(user)

    if user_is_authority:
        issues = Issue.objects.all().select_related('category', 'reported_by')
        issues = get_issues_for_authority(issues, user)
        return render(request, 'issues.html', {
            'issues': issues,
            'is_authority': True,
            'page_title': 'Manage All Issues',
        })
    return redirect('all_issues')


def all_issues(request):
    """Browse all reported issues (public/citizen view)."""
    issues = Issue.objects.all().select_related('category', 'reported_by').order_by('-created_at')
    return render(request, 'issues.html', {
        'issues': issues,
        'is_authority': False,
        'page_title': 'Browse All Issues',
    })
@login_required
def my_issues(request):
    issues = Issue.objects.filter(reported_by=request.user)
    return render(request, 'my_issues.html', {'issues': issues})

@login_required
def authority_update_issue(request, issue_id):
    issue = get_object_or_404(Issue, id=issue_id)

    # Authority permission check: must be admin or in an authority group
    if not (
        request.user.is_superuser or
        request.user.groups.filter(
            name__in=[
                'EnvironmentAuthority',
                'DevelopmentAuthority',
                'RoadAuthority'
            ]
        ).exists()
    ):
        messages.error(request, "You are not authorized to update this issue.")
        return redirect('user_dashboard')

    # Restrict by category: DevelopmentAuthority only Development, EnvironmentAuthority only Environment
    allowed_types = get_authority_category_types(request.user)
    if allowed_types is not None and issue.category.type not in allowed_types:
        messages.error(request, "You can only update issues in your authority's category.")
        return redirect('authority_dashboard')

    if request.method == 'POST':
        form = IssueStatusForm(request.POST, request.FILES, instance=issue)

        if form.is_valid():
            issue = form.save(commit=False)

            # MUST upload image when resolving
            if issue.status == 'Resolved':
                if not issue.resolution_image:
                    messages.error(
                        request,
                        "Resolution image is required when resolving an issue."
                    )
                    return redirect('authority_update_issue', issue_id=issue.id)

                issue.resolved_by = request.user
                issue.resolved_at = timezone.now()

            issue.save()
            messages.success(request, "Issue status updated successfully.")
            return redirect('authority_dashboard')

    else:
        form = IssueStatusForm(instance=issue)

    return render(request, 'authority_update_issue.html', {
        'form': form,
        'issue': issue
    })
    
@login_required
def approve_issue(request, issue_id):
    issue = get_object_or_404(
        Issue,
        id=issue_id,
        reported_by=request.user
    )

    if issue.user_approved:
        messages.warning(request, "You already approved this issue.")
        return redirect('my_issues')

    if issue.status == 'Resolved' and issue.resolution_image:
        issue.user_approved = True
        issue.save()
        messages.success(request, "Issue approved successfully.")
    else:
        messages.error(
            request,
            "Issue can be approved only after it is resolved with proof image."
        )

    return redirect('my_issues')