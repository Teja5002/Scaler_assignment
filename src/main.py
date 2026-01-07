import sys, os
sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from utils.db import init_db
from generators.organizations import generate_org
from generators.users import generate_users
from generators.teams import generate_teams
from generators.projects import generate_projects
from generators.sections import generate_sections
from generators.tasks import generate_tasks
from utils.reports import show_output_report

def main():

    # 1. clean initialization
    init_db()

    # 2. generation pipeline
    org_id = generate_org()
    users = generate_users(org_id)
    teams = generate_teams(org_id)
    projects = generate_projects(teams)
    sections = generate_sections(projects)

    generate_tasks(projects, sections, users)

    # 3. show outputs
    show_output_report()

    print("\nDatabase created at:",
          os.path.join("output","asana_simulation.sqlite"))

if __name__ == "__main__":
    main()
