import os
import pathlib

from diagrams import Diagram, Cluster, Edge
from diagrams.aws.compute import ECS
from diagrams.aws.network import APIGateway, ALB
from diagrams.aws.database import Aurora
from diagrams.aws.general import InternetGateway

# Optional: Use a SaaS Auth0 icon if available (fallback to Internet icon).
try:
    from diagrams.saas.identity import Auth0 as Auth0Icon
except Exception:
    Auth0Icon = InternetGateway

# Configurable metadata
ACCOUNT_NAME = "Golden Bridge"
REGION = os.getenv("AWS_REGION", "us-east-1")
AZS = os.getenv("AWS_AZS", f"{REGION}a,{REGION}b,{REGION}c").split(",")

OUT_DIR = os.getenv("OUT_DIR", "out")
FILENAME = os.getenv("FILENAME", "golden_bridge")
OUT_FORMAT = os.getenv("OUT_FORMAT", "png")

# Ensure output directory exists
pathlib.Path(OUT_DIR).mkdir(parents=True, exist_ok=True)

diagram_title = f"{ACCOUNT_NAME} – AWS Architecture"

with Diagram(
    diagram_title,
    filename=os.path.join(OUT_DIR, FILENAME),
    outformat=OUT_FORMAT,
    show=False,
    direction="TB",
):
    users = InternetGateway("Users (Public Internet)")

    # External Identity Provider
    auth0 = Auth0Icon("Auth0 (External)")

    with Cluster(f"AWS Account: {ACCOUNT_NAME}"):
        with Cluster(f"Region: {REGION}"):
            # Front doors
            api_gw = APIGateway("API Gateway (REST)")
            alb = ALB("Application Load Balancer (Portal)")

            users >> Edge(label="HTTPS") >> api_gw
            users >> Edge(label="HTTPS") >> alb

            with Cluster("ECS Cluster"):
                # Distribute tasks across 3 AZs
                api_tasks = []
                portal_tasks = []

                for az in AZS:
                    with Cluster(f"AZ: {az}"):
                        # Using ECS icon for simplicity as task representation
                        api_task = ECS(f"API Task ({az})")
                        portal_task = ECS(f"Portal Task ({az})")
                        api_tasks.append(api_task)
                        portal_tasks.append(portal_task)

                # API via API Gateway -> API tasks
                for t in api_tasks:
                    api_gw >> Edge(label="Invoke REST API") >> t

                # Portal via ALB -> Portal tasks
                for t in portal_tasks:
                    alb >> Edge(label="HTTP/HTTPS") >> t

            # Shared database (Aurora PostgreSQL, multi-AZ)
            with Cluster("Aurora PostgreSQL (Multi-AZ)"):
                aurora = Aurora("DB Cluster")

            # Tasks talk to the DB
            for t in api_tasks + portal_tasks:
                t >> Edge(label="JDBC/PG") >> aurora

            # External calls to Auth0 from tasks
            for t in api_tasks + portal_tasks:
                t >> Edge(label="OIDC/OAuth") >> auth0
