from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.utils import timezone
from .models import Issue
from .forms import IssueForm, VolunteerLoginForm, VolunteerVerifyForm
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


def volunteer_dashboard(request):
    """
    Volunteer home page (separate Volunteer tab).
    Shows pending issues that need on-site verification, filtered by authority type.
    """
    if not request.session.get('is_volunteer'):
        # Not logged in as volunteer – go to volunteer login page
        return redirect('volunteer_login')

    # Determine which authority's issues to show: Development or Environment
    authority_type = request.GET.get('type') or request.session.get('volunteer_authority') or 'Development'
    if authority_type not in ['Development', 'Environment']:
        authority_type = 'Development'

    # Remember the volunteer's chosen authority in the session
    request.session['volunteer_authority'] = authority_type

    issues_qs = (
        Issue.objects
        .filter(
            status='Pending',
            category__type=authority_type,
            send_to_volunteer=True,
            is_verified=False,
        )
        .select_related('category', 'reported_by')
        .order_by('-created_at')
    )

    return render(request, 'volunteer_dashboard.html', {
        'issues': issues_qs,
        'current_authority_type': authority_type,
    })


def volunteer_login(request):
    """
    Separate login for volunteers.
    Uses fixed credentials: username 'Volunteer' and password '1234'.
    """
    if request.method == 'POST':
        form = VolunteerLoginForm(request.POST)
        if form.is_valid():
            username = form.cleaned_data['username']
            password = form.cleaned_data['password']

            if username == "Volunteer" and password == "1234":
                request.session['is_volunteer'] = True
                request.session['volunteer_username'] = username
                # No success message – avoids red text on login page
                return redirect('volunteer_dashboard')

            messages.error(request, "Invalid volunteer credentials.")
    else:
        form = VolunteerLoginForm()

    return render(request, 'volunteer_login.html', {'form': form})


def volunteer_logout(request):
    """Logout only the volunteer session (does not affect Django auth users)."""
    request.session.pop('is_volunteer', None)
    request.session.pop('volunteer_username', None)
    request.session.pop('volunteer_authority', None)
    # No message – avoids red text on login page
    return redirect('login')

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
def send_to_volunteer(request, issue_id):
    """
    Authority/admin marks an issue as requiring volunteer verification.
    Volunteer will then see it in their tab and verify on-site.
    """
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
        messages.error(request, "You are not authorized to send this issue to volunteer.")
        return redirect('user_dashboard')

    # Restrict by category: DevelopmentAuthority only Development, EnvironmentAuthority only Environment
    allowed_types = get_authority_category_types(request.user)
    if allowed_types is not None and issue.category.type not in allowed_types:
        messages.error(request, "You can only send issues in your authority's category to volunteers.")
        return redirect('authority_dashboard')

    if issue.status != 'Pending':
        messages.warning(request, "Only pending issues can be sent to volunteers for verification.")
        return redirect('issue_list')

    issue.send_to_volunteer = True
    # Reset previous volunteer verification, if any, when re-sending
    issue.is_verified = False
    issue.volunteer_name = ""
    issue.volunteer_authority = ""
    issue.verified_at = None
    issue.save()

    messages.success(request, "Issue sent to volunteer for on-site verification.")
    return redirect('issue_list')


def volunteer(request, issue_id):
    """
    Volunteer function: a volunteer goes on-site, verifies the issue is real,
    and then the authority starts working on it (status -> In Progress).
    """
    if not request.session.get('is_volunteer'):
        return redirect('volunteer_login')

    issue = get_object_or_404(Issue, id=issue_id)

    if request.method == "POST":
        form = VolunteerVerifyForm(request.POST)
        if form.is_valid():
            # Only allow verification when issue is still Pending
            if issue.status != 'Pending':
                messages.warning(request, "Only pending issues can be verified by a volunteer.")
                return redirect('volunteer_dashboard')

            # Volunteer is either Development or Environment – from session / dashboard tab
            authority_type = request.session.get('volunteer_authority') or issue.category.type
            if authority_type not in ['Development', 'Environment']:
                authority_type = issue.category.type

            # Ensure volunteer verifies only matching authority issues
            if issue.category.type != authority_type:
                messages.error(
                    request,
                    "You can only verify issues that belong to your selected authority."
                )
                return redirect('volunteer_dashboard')

            # Mark as verified, but DO NOT change the issue status.
            issue.is_verified = True
            issue.verified_at = timezone.now()
            issue.volunteer_name = form.cleaned_data['name']
            issue.volunteer_authority = authority_type
            issue.volunteer_phone = form.cleaned_data['phone']
            issue.save()

            messages.success(
                request,
                "Issue verified on-site by volunteer. Authority can now update its status."
            )
            return redirect('volunteer_dashboard')
    else:
        form = VolunteerVerifyForm()

    return render(request, 'volunteer.html', {
        'issue': issue,
        'form': form,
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