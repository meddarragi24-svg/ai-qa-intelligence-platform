from models.issue import Issue


def create_issue(
    issue_id: int,
    title: str,
    description: str,
    priority: str,
    status: str
) -> Issue:

    issue = Issue(
        issue_id=issue_id,
        title=title,
        description=description,
        priority=priority,
        status=status
    )

    return issue


def display_issue(issue: Issue) -> None:

    print(f"Issue ID: {issue.issue_id}")
    print(f"Title: {issue.title}")
    print(f"Description: {issue.description}")
    print(f"Priority: {issue.priority}")
    print(f"Status: {issue.status}")

def get_issues_by_priority(issues, priority):
    filtered_issues = []
    for issue in issues:
        if issue.priority.lower()==priority.lower():
            filtered_issues.append(issue)

    return filtered_issues

def count_issues_by_status(issues, status):
    count = 0
    for issue in issues:
        if issue.status.lower() == status.lower():
            count += 1

    return count

def count_issues_by_status(issues, status): 
    count = 0
    for issue in issues:
        if issue.status.lower() == status.lower():
            count += 1

    return count

def get_issues_by_status(issues, status):
    filtered_issues = []
    for issue in issues:
        if issue.status.lower() == status.lower():
            filtered_issues.append(issue)

    return filtered_issues