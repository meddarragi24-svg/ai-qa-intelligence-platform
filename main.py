from services.issue_service import (
    create_issue,
    display_issue,
    get_issues_by_priority,
    count_issues_by_status,
    get_issues_by_status
)


def main():

    issues = [
        create_issue(1001, "Duplicate banner", "Duplicate banner appears.", "High", "Open"),
        create_issue(1002, "Incorrect button label", "Wrong label.", "Medium", "Open"),
        create_issue(1003, "500 error", "Server error.", "Critical", "Open"),
        create_issue(1004, "Disabled button", "Button is disabled.", "High", "Closed")
    ]

    for issue in issues:
        display_issue(issue)
        print()

    critical_issues = get_issues_by_priority(issues, "Critical")
    for issue in critical_issues:
        display_issue(issue)
        print()

    open_issues = get_issues_by_status(issues, "Open")
    for issue in open_issues:
        display_issue(issue)
        print()
    total_open_issues = count_issues_by_status(issues, "Open")
    print(f"Total Open Issues: {total_open_issues}")
    
if __name__ == "__main__":
    main()