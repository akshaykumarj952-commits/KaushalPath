"""Curated role requirements and free learning resources.

Claude picks resources by ID from RESOURCES, so every link shown to a student
comes from this file rather than being written by the model.
"""


def _r(title: str, url: str, kind: str) -> dict:
    return {"title": title, "url": url, "type": kind}


RESOURCES: dict[str, dict] = {
    # Languages
    "py-tutorial": _r("The Python Tutorial", "https://docs.python.org/3/tutorial/", "docs"),
    "py-fcc": _r("Python for Beginners (freeCodeCamp)", "https://www.youtube.com/watch?v=rfscVS0vtbw", "video"),
    "js-info": _r("The Modern JavaScript Tutorial", "https://javascript.info/", "docs"),
    "js-mdn": _r("MDN JavaScript Guide", "https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide", "docs"),
    "ts-handbook": _r("TypeScript Handbook", "https://www.typescriptlang.org/docs/handbook/intro.html", "docs"),
    "java-dev": _r("Learn Java (dev.java)", "https://dev.java/learn/", "docs"),
    # Web
    "html-mdn": _r("MDN HTML learning path", "https://developer.mozilla.org/en-US/docs/Web/HTML", "docs"),
    "css-mdn": _r("MDN CSS reference and guides", "https://developer.mozilla.org/en-US/docs/Web/CSS", "docs"),
    "css-webdev": _r("Learn CSS (web.dev)", "https://web.dev/learn/css", "course"),
    "react-learn": _r("React: official Learn guide", "https://react.dev/learn", "docs"),
    "vitest": _r("Vitest Getting Started", "https://vitest.dev/guide/", "docs"),
    "testing-library": _r("Testing Library docs", "https://testing-library.com/docs/", "docs"),
    "a11y-webdev": _r("Learn Accessibility (web.dev)", "https://web.dev/learn/accessibility", "course"),
    "node-learn": _r("Node.js: Learn", "https://nodejs.org/learn", "docs"),
    "fullstack-open": _r("Full Stack Open", "https://fullstackopen.com/en/", "course"),
    # Backend
    "fastapi": _r("FastAPI Tutorial", "https://fastapi.tiangolo.com/tutorial/", "docs"),
    "rest-api": _r("REST API Tutorial", "https://restfulapi.net/", "docs"),
    "system-design": _r("System Design Primer", "https://github.com/donnemartin/system-design-primer", "docs"),
    "mongodb": _r("MongoDB University", "https://learn.mongodb.com/", "course"),
    "redis": _r("Redis documentation", "https://redis.io/docs/latest/", "docs"),
    # Data
    "sql-bolt": _r("SQLBolt interactive lessons", "https://sqlbolt.com/", "course"),
    "sql-mode": _r("PostgreSQL Tutorial", "https://www.postgresql.org/docs/current/tutorial.html", "docs"),
    "spark": _r("Apache Spark Quick Start", "https://spark.apache.org/docs/latest/quick-start.html", "docs"),
    "kafka": _r("Apache Kafka documentation", "https://kafka.apache.org/documentation/", "docs"),
    "airflow": _r("Apache Airflow Tutorials", "https://airflow.apache.org/docs/apache-airflow/stable/tutorial/index.html", "docs"),
    "dbt": _r("dbt Learn", "https://learn.getdbt.com/", "course"),
    "de-zoomcamp": _r("Data Engineering Zoomcamp", "https://github.com/DataTalksClub/data-engineering-zoomcamp", "course"),
    "data-modeling": _r("Kimball dimensional modeling techniques", "https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/", "docs"),
    "kaggle-pandas": _r("Kaggle: Pandas", "https://www.kaggle.com/learn/pandas", "course"),
    "kaggle-cleaning": _r("Kaggle: Data Cleaning", "https://www.kaggle.com/learn/data-cleaning", "course"),
    "excel": _r("Microsoft Excel help and learning", "https://support.microsoft.com/en-us/excel", "docs"),
    "powerbi": _r("Microsoft Learn: Power BI", "https://learn.microsoft.com/en-us/training/powerplatform/power-bi", "course"),
    "tableau": _r("Tableau free training videos", "https://www.tableau.com/learn/training", "video"),
    "khan-stats": _r("Khan Academy: Statistics and Probability", "https://www.khanacademy.org/math/statistics-probability", "course"),
    "statquest": _r("StatQuest (YouTube)", "https://www.youtube.com/@statquest", "video"),
    # ML
    "ml-crash": _r("Google Machine Learning Crash Course", "https://developers.google.com/machine-learning/crash-course", "course"),
    "pytorch": _r("PyTorch Tutorials", "https://docs.pytorch.org/tutorials/", "docs"),
    "tensorflow": _r("TensorFlow Tutorials", "https://www.tensorflow.org/tutorials", "docs"),
    "kaggle-features": _r("Kaggle: Feature Engineering", "https://www.kaggle.com/learn/feature-engineering", "course"),
    "mlops-zoomcamp": _r("MLOps Zoomcamp", "https://github.com/DataTalksClub/mlops-zoomcamp", "course"),
    "made-with-ml": _r("Made With ML", "https://madewithml.com/", "course"),
    # Infra
    "docker": _r("Docker: Get Started", "https://docs.docker.com/learn/", "docs"),
    "docker-video": _r("Docker tutorial (TechWorld with Nana)", "https://www.youtube.com/watch?v=3c-iBn73dDE", "video"),
    "k8s": _r("Kubernetes Tutorials", "https://kubernetes.io/docs/tutorials/", "docs"),
    "terraform": _r("Terraform Tutorials", "https://developer.hashicorp.com/terraform/tutorials", "docs"),
    "gh-actions": _r("GitHub Actions documentation", "https://docs.github.com/en/actions", "docs"),
    "git-book": _r("Pro Git book", "https://git-scm.com/book/en/v2", "docs"),
    "linux-journey": _r("Linux Journey", "https://labex.io/linuxjourney", "course"),
    "missing-semester": _r("MIT: The Missing Semester", "https://missing.csail.mit.edu/", "course"),
    "prometheus": _r("Prometheus: Getting Started", "https://prometheus.io/docs/prometheus/latest/getting_started/", "docs"),
    "grafana": _r("Grafana Tutorials", "https://grafana.com/tutorials/", "docs"),
    "networking": _r("Cloudflare Learning Center", "https://www.cloudflare.com/learning/", "docs"),
    "aws-skill": _r("AWS Skill Builder", "https://skillbuilder.aws/", "course"),
    "gcp-skills": _r("Google Cloud Skills Boost", "https://www.skills.google/", "course"),
    # Mobile and security
    "android": _r("Android Developers courses", "https://developer.android.com/courses", "course"),
    "swift": _r("Apple: Develop in Swift tutorials", "https://developer.apple.com/tutorials/develop-in-swift/", "course"),
    "react-native": _r("React Native documentation", "https://reactnative.dev/docs/getting-started", "docs"),
    "flutter": _r("Flutter documentation", "https://docs.flutter.dev/", "docs"),
    "owasp": _r("OWASP Top Ten", "https://owasp.org/projects/top-ten", "docs"),
    "portswigger": _r("PortSwigger Web Security Academy", "https://portswigger.net/web-security", "course"),
    "tryhackme": _r("TryHackMe learning paths", "https://tryhackme.com/", "course"),
}


def _s(name: str, required: int, resources: list[str]) -> dict:
    """`required` is the proficiency (0-100) expected of a job-ready junior."""
    return {"name": name, "required": required, "resources": resources}


ROLES: dict[str, dict] = {
    "data-engineer": {
        "title": "Data Engineer",
        "blurb": "Build the pipelines and warehouses that move data.",
        "skills": [
            _s("Python", 80, ["py-tutorial", "py-fcc"]),
            _s("SQL", 85, ["sql-bolt", "sql-mode"]),
            _s("Spark", 65, ["spark", "de-zoomcamp"]),
            _s("Kafka", 60, ["kafka", "de-zoomcamp"]),
            _s("Airflow", 70, ["airflow", "de-zoomcamp"]),
            _s("AWS/GCP", 65, ["aws-skill", "gcp-skills"]),
            _s("Docker", 65, ["docker", "docker-video"]),
            _s("Data Modeling", 75, ["data-modeling"]),
            _s("ETL", 80, ["de-zoomcamp", "airflow"]),
            _s("dbt", 60, ["dbt"]),
        ],
    },
    "ml-engineer": {
        "title": "ML Engineer",
        "blurb": "Train models and ship them to production.",
        "skills": [
            _s("Python", 85, ["py-tutorial", "py-fcc"]),
            _s("PyTorch/TensorFlow", 75, ["pytorch", "tensorflow", "ml-crash"]),
            _s("MLOps", 65, ["mlops-zoomcamp", "made-with-ml"]),
            _s("Docker", 65, ["docker", "docker-video"]),
            _s("SQL", 60, ["sql-bolt"]),
            _s("Feature Engineering", 70, ["kaggle-features", "ml-crash"]),
            _s("Model Deployment", 70, ["made-with-ml", "fastapi", "mlops-zoomcamp"]),
        ],
    },
    "frontend-developer": {
        "title": "Frontend Developer",
        "blurb": "Craft fast, accessible interfaces.",
        "skills": [
            _s("JavaScript", 85, ["js-info", "js-mdn"]),
            _s("React", 80, ["react-learn", "fullstack-open"]),
            _s("TypeScript", 70, ["ts-handbook"]),
            _s("CSS", 80, ["css-webdev", "css-mdn"]),
            _s("HTML", 80, ["html-mdn"]),
            _s("Testing", 60, ["vitest", "testing-library"]),
            _s("Git", 70, ["git-book"]),
            _s("Accessibility", 60, ["a11y-webdev"]),
        ],
    },
    "backend-developer": {
        "title": "Backend Developer",
        "blurb": "Design APIs, data stores and services.",
        "skills": [
            _s("Python/Node/Java", 80, ["py-tutorial", "node-learn", "java-dev"]),
            _s("REST APIs", 80, ["rest-api", "fastapi"]),
            _s("SQL", 75, ["sql-bolt", "sql-mode"]),
            _s("NoSQL", 55, ["mongodb", "redis"]),
            _s("Docker", 65, ["docker", "docker-video"]),
            _s("CI/CD", 60, ["gh-actions"]),
            _s("System Design", 60, ["system-design"]),
        ],
    },
    "devops-engineer": {
        "title": "DevOps Engineer",
        "blurb": "Automate delivery and keep systems healthy.",
        "skills": [
            _s("Docker", 85, ["docker", "docker-video"]),
            _s("Kubernetes", 70, ["k8s"]),
            _s("CI/CD", 80, ["gh-actions"]),
            _s("Terraform", 65, ["terraform"]),
            _s("AWS/GCP", 75, ["aws-skill", "gcp-skills"]),
            _s("Linux", 80, ["linux-journey", "missing-semester"]),
            _s("Monitoring", 60, ["prometheus", "grafana"]),
            _s("Networking", 65, ["networking"]),
        ],
    },
    "data-analyst": {
        "title": "Data Analyst",
        "blurb": "Turn raw data into decisions.",
        "skills": [
            _s("SQL", 80, ["sql-bolt", "sql-mode"]),
            _s("Python", 65, ["py-tutorial", "kaggle-pandas"]),
            _s("Excel", 80, ["excel"]),
            _s("Tableau/PowerBI", 75, ["tableau", "powerbi"]),
            _s("Statistics", 70, ["khan-stats", "statquest"]),
            _s("Data Cleaning", 75, ["kaggle-cleaning", "kaggle-pandas"]),
        ],
    },
    "full-stack-developer": {
        "title": "Full Stack Developer",
        "blurb": "Own features from database to browser.",
        "skills": [
            _s("JavaScript", 80, ["js-info", "js-mdn"]),
            _s("React", 75, ["react-learn", "fullstack-open"]),
            _s("Node.js", 70, ["node-learn", "fullstack-open"]),
            _s("REST APIs", 75, ["rest-api", "fullstack-open"]),
            _s("SQL", 65, ["sql-bolt", "sql-mode"]),
            _s("HTML", 70, ["html-mdn"]),
            _s("CSS", 70, ["css-webdev", "css-mdn"]),
            _s("Git", 70, ["git-book"]),
            _s("Docker", 50, ["docker"]),
        ],
    },
    "mobile-developer": {
        "title": "Mobile Developer",
        "blurb": "Build apps for Android and iOS.",
        "skills": [
            _s("Kotlin/Swift", 75, ["android", "swift"]),
            _s("React Native/Flutter", 65, ["react-native", "flutter"]),
            _s("Mobile UI Design", 65, ["android", "swift"]),
            _s("REST APIs", 70, ["rest-api"]),
            _s("Local Storage", 55, ["android"]),
            _s("Testing", 55, ["android", "flutter"]),
            _s("Git", 70, ["git-book"]),
        ],
    },
    "cloud-engineer": {
        "title": "Cloud Engineer",
        "blurb": "Design and run infrastructure in the cloud.",
        "skills": [
            _s("AWS/GCP", 80, ["aws-skill", "gcp-skills"]),
            _s("Linux", 75, ["linux-journey", "missing-semester"]),
            _s("Networking", 75, ["networking"]),
            _s("Terraform", 70, ["terraform"]),
            _s("Docker", 70, ["docker", "docker-video"]),
            _s("Kubernetes", 55, ["k8s"]),
            _s("Python", 55, ["py-tutorial"]),
            _s("Cloud Security", 60, ["aws-skill", "owasp"]),
        ],
    },
    "security-analyst": {
        "title": "Cybersecurity Analyst",
        "blurb": "Find, monitor and fix security weaknesses.",
        "skills": [
            _s("Networking", 80, ["networking"]),
            _s("Linux", 75, ["linux-journey", "missing-semester"]),
            _s("Web Security", 75, ["owasp", "portswigger"]),
            _s("Python", 55, ["py-tutorial"]),
            _s("Security Monitoring", 65, ["tryhackme"]),
            _s("Incident Response", 55, ["tryhackme"]),
            _s("Cryptography Basics", 55, ["networking", "tryhackme"]),
        ],
    },
}


def all_skill_names() -> list[str]:
    """Every unique skill across roles, for the manual picker."""
    return sorted({s["name"] for role in ROLES.values() for s in role["skills"]}, key=str.lower)
