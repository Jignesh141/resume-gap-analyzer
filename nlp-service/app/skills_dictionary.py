"""
Comprehensive dictionary of technical and professional skills with synonyms and related terms.
Organized by category for easy lookup and matching.
"""

SKILLS_DICTIONARY = {
    "programming_languages": {
        "Python": ["python", "py", "python3"],
        "Java": ["java", "jvm"],
        "JavaScript": ["javascript", "js", "typescript", "ts"],
        "TypeScript": ["typescript", "ts"],
        "C++": ["c++", "cpp", "c plus plus"],
        "C#": ["c#", "csharp", "c sharp"],
        "Go": ["golang", "go"],
        "Rust": ["rust"],
        "Kotlin": ["kotlin"],
        "Swift": ["swift"],
        "Objective-C": ["objective-c", "objc"],
        "PHP": ["php"],
        "Ruby": ["ruby"],
        "R": ["r language", "r programming"],
        "MATLAB": ["matlab"],
        "Scala": ["scala"],
        "Clojure": ["clojure"],
        "Haskell": ["haskell"],
        "Perl": ["perl"],
        "Bash": ["bash", "shell script", "sh"],
        "SQL": ["sql", "plsql", "tsql", "sqlite"],
        "HTML": ["html", "html5"],
        "CSS": ["css", "css3", "scss", "sass"],
    },
    "web_frameworks": {
        "React": ["react", "reactjs", "react.js"],
        "Vue.js": ["vue", "vuejs", "vue.js"],
        "Angular": ["angular", "angularjs", "angular.js"],
        "Next.js": ["next", "nextjs", "next.js"],
        "Django": ["django"],
        "Flask": ["flask"],
        "FastAPI": ["fastapi"],
        "Express.js": ["express", "expressjs", "express.js"],
        "Spring": ["spring", "spring boot", "spring framework"],
        "ASP.NET": ["asp.net", "aspnet", ".net"],
        ".NET Core": [".net core", "dotnet core"],
        "Ruby on Rails": ["ruby on rails", "rails", "ror"],
        "Laravel": ["laravel"],
        "Symfony": ["symfony"],
        "Ember.js": ["ember", "emberjs"],
        "Meteor": ["meteor"],
        "Nest.js": ["nestjs", "nest.js"],
        "Svelte": ["svelte"],
        "Gin": ["gin"],
    },
    "databases": {
        "PostgreSQL": ["postgresql", "postgres", "psql"],
        "MySQL": ["mysql"],
        "MongoDB": ["mongodb", "mongo"],
        "Oracle": ["oracle", "oracle database"],
        "SQL Server": ["sql server", "mssql"],
        "Redis": ["redis"],
        "Cassandra": ["cassandra"],
        "DynamoDB": ["dynamodb"],
        "Elasticsearch": ["elasticsearch"],
        "Firebase": ["firebase"],
        "Firestore": ["firestore"],
        "CouchDB": ["couchdb"],
        "MariaDB": ["mariadb"],
        "Neo4j": ["neo4j"],
        "RethinkDB": ["rethinkdb"],
        "InfluxDB": ["influxdb"],
        "TimescaleDB": ["timescaledb"],
    },
    "cloud_platforms": {
        "AWS": ["aws", "amazon web services", "amazon aws"],
        "Azure": ["azure", "microsoft azure"],
        "Google Cloud": ["google cloud", "gcp", "google cloud platform"],
        "Heroku": ["heroku"],
        "DigitalOcean": ["digitalocean", "digital ocean"],
        "Linode": ["linode"],
        "Alibaba Cloud": ["alibaba cloud"],
        "IBM Cloud": ["ibm cloud"],
    },
    "aws_services": {
        "EC2": ["ec2", "elastic compute cloud"],
        "S3": ["s3", "simple storage service"],
        "Lambda": ["lambda", "aws lambda"],
        "RDS": ["rds", "relational database service"],
        "DynamoDB": ["dynamodb"],
        "SQS": ["sqs", "simple queue service"],
        "SNS": ["sns", "simple notification service"],
        "CloudFormation": ["cloudformation"],
        "ECS": ["ecs", "elastic container service"],
        "EKS": ["eks", "elastic kubernetes service"],
        "VPC": ["vpc", "virtual private cloud"],
        "IAM": ["iam", "identity and access management"],
        "CloudWatch": ["cloudwatch"],
        "API Gateway": ["api gateway"],
    },
    "containerization": {
        "Docker": ["docker", "containerization"],
        "Kubernetes": ["kubernetes", "k8s", "k8"],
        "Docker Compose": ["docker compose", "docker-compose"],
        "Podman": ["podman"],
        "OpenShift": ["openshift"],
    },
    "devops_tools": {
        "Jenkins": ["jenkins"],
        "GitLab CI": ["gitlab ci", "gitlab-ci"],
        "GitHub Actions": ["github actions"],
        "CircleCI": ["circleci"],
        "Travis CI": ["travis ci", "travisci"],
        "Terraform": ["terraform"],
        "Ansible": ["ansible"],
        "Chef": ["chef"],
        "Puppet": ["puppet"],
        "Prometheus": ["prometheus"],
        "Grafana": ["grafana"],
        "ELK Stack": ["elk stack", "elasticsearch logstash kibana"],
        "Datadog": ["datadog"],
        "New Relic": ["new relic"],
    },
    "version_control": {
        "Git": ["git"],
        "GitHub": ["github"],
        "GitLab": ["gitlab"],
        "Bitbucket": ["bitbucket"],
        "Subversion": ["subversion", "svn"],
        "Mercurial": ["mercurial"],
    },
    "message_queues": {
        "RabbitMQ": ["rabbitmq", "rabbit mq"],
        "Kafka": ["kafka", "apache kafka"],
        "ActiveMQ": ["activemq", "active mq"],
        "NATS": ["nats"],
        "AWS SQS": ["sqs"],
        "Google Pub/Sub": ["pub/sub", "pubsub"],
    },
    "data_technologies": {
        "Hadoop": ["hadoop"],
        "Spark": ["spark", "apache spark"],
        "Hive": ["hive"],
        "Pig": ["pig"],
        "Flink": ["flink", "apache flink"],
        "Airflow": ["airflow"],
        "Databricks": ["databricks"],
        "Snowflake": ["snowflake"],
        "BigQuery": ["bigquery", "big query"],
        "Redshift": ["redshift"],
        "Dask": ["dask"],
        "Pandas": ["pandas"],
        "NumPy": ["numpy", "num py"],
        "SciPy": ["scipy", "sci py"],
    },
    "machine_learning": {
        "TensorFlow": ["tensorflow"],
        "PyTorch": ["pytorch"],
        "Scikit-learn": ["scikit-learn", "sklearn"],
        "Keras": ["keras"],
        "OpenCV": ["opencv"],
        "NLTK": ["nltk"],
        "spaCy": ["spacy"],
        "XGBoost": ["xgboost"],
        "LightGBM": ["lightgbm"],
        "Hugging Face": ["hugging face"],
        "ONNX": ["onnx"],
        "MLflow": ["mlflow"],
        "Jupyter": ["jupyter"],
        "Anaconda": ["anaconda"],
    },
    "testing_frameworks": {
        "JUnit": ["junit"],
        "TestNG": ["testng"],
        "Pytest": ["pytest"],
        "Mocha": ["mocha"],
        "Jasmine": ["jasmine"],
        "Jest": ["jest"],
        "Cypress": ["cypress"],
        "Selenium": ["selenium"],
        "Appium": ["appium"],
        "PostMan": ["postman"],
        "Insomnia": ["insomnia"],
        "LoadRunner": ["loadrunner", "load runner"],
        "JMeter": ["jmeter"],
    },
    "orms_mappers": {
        "Hibernate": ["hibernate"],
        "JPA": ["jpa", "java persistence api"],
        "MyBatis": ["mybatis"],
        "SQLAlchemy": ["sqlalchemy"],
        "Sequelize": ["sequelize"],
        "Typeorm": ["typeorm"],
        "Prisma": ["prisma"],
        "Eloquent": ["eloquent"],
        "ActiveRecord": ["activerecord"],
    },
    "design_patterns": {
        "MVC": ["mvc", "model view controller"],
        "MVVM": ["mvvm", "model view viewmodel"],
        "MVP": ["mvp", "model view presenter"],
        "Microservices": ["microservices", "microservice", "micro-service"],
        "SOA": ["soa", "service oriented architecture"],
        "Event-Driven": ["event-driven", "event driven"],
        "CQRS": ["cqrs", "command query responsibility segregation"],
        "Saga": ["saga pattern"],
        "Hexagonal Architecture": ["hexagonal architecture", "ports and adapters"],
        "Clean Architecture": ["clean architecture"],
        "Domain-Driven Design": ["ddd", "domain-driven design"],
    },
    "methodologies": {
        "Agile": ["agile"],
        "Scrum": ["scrum"],
        "Kanban": ["kanban"],
        "Waterfall": ["waterfall"],
        "XP": ["extreme programming", "xp"],
        "Lean": ["lean"],
        "DevOps": ["devops"],
        "TDD": ["tdd", "test-driven development"],
        "BDD": ["bdd", "behavior-driven development"],
        "CI/CD": ["ci/cd", "continuous integration", "continuous deployment"],
    },
    "soft_skills": {
        "Leadership": ["leadership", "leader", "leading", "manages", "managed"],
        "Communication": ["communication", "communicative", "presenting"],
        "Problem Solving": ["problem solving", "problem-solving", "analytical"],
        "Team Collaboration": ["team collaboration", "collaboration", "collaborative", "team player"],
        "Project Management": ["project management", "project manager", "pm"],
        "Mentoring": ["mentoring", "mentor", "mentored"],
        "Coaching": ["coaching", "coach"],
        "Presentation Skills": ["presentation", "presenting"],
        "Negotiation": ["negotiation", "negotiating"],
        "Critical Thinking": ["critical thinking", "critical-thinking"],
    },
    "apis_protocols": {
        "REST": ["rest", "restful", "rest api"],
        "GraphQL": ["graphql"],
        "gRPC": ["grpc"],
        "SOAP": ["soap"],
        "OAuth": ["oauth", "oauth2"],
        "JWT": ["jwt", "json web token"],
        "SAML": ["saml"],
        "OpenID": ["openid", "openid connect"],
        "WebSocket": ["websocket", "web socket"],
        "MQTT": ["mqtt"],
        "HTTP": ["http", "https"],
    },
    "security": {
        "OAuth2": ["oauth2"],
        "JWT": ["jwt"],
        "HTTPS": ["https", "ssl/tls", "ssl", "tls"],
        "Encryption": ["encryption", "encrypted"],
        "Hashing": ["hashing", "hash"],
        "OWASP": ["owasp"],
        "Penetration Testing": ["penetration testing", "pentest"],
        "Vulnerability Assessment": ["vulnerability assessment"],
        "Security Audit": ["security audit"],
        "Two-Factor Authentication": ["two-factor", "2fa", "mfa"],
    },
    "monitoring_observability": {
        "Logging": ["logging", "log aggregation"],
        "Monitoring": ["monitoring", "monitoring systems"],
        "Tracing": ["tracing", "distributed tracing"],
        "APM": ["apm", "application performance monitoring"],
        "Alerting": ["alerting", "alert"],
        "Dashboarding": ["dashboarding", "dashboard"],
        "ELK Stack": ["elk", "elasticsearch logstash kibana"],
        "Splunk": ["splunk"],
    },
    "architecture_concepts": {
        "Scalability": ["scalability", "scalable", "scaling"],
        "High Availability": ["high availability", "ha", "fault tolerance"],
        "Load Balancing": ["load balancing", "load-balancing"],
        "Caching": ["caching", "cache", "redis"],
        "CDN": ["cdn", "content delivery network"],
        "Database Replication": ["replication", "master-slave"],
        "Sharding": ["sharding"],
        "Partitioning": ["partitioning"],
        "Data Consistency": ["consistency", "acid", "eventual consistency"],
    },
    "tools": {
        "Maven": ["maven"],
        "Gradle": ["gradle"],
        "npm": ["npm"],
        "yarn": ["yarn"],
        "pip": ["pip"],
        "Webpack": ["webpack"],
        "Gulp": ["gulp"],
        "Grunt": ["grunt"],
        "Sass": ["sass"],
        "Less": ["less"],
        "ESLint": ["eslint"],
        "Prettier": ["prettier"],
        "Linter": ["linter", "linting"],
    },
    "mobile_development": {
        "iOS": ["ios", "ios development"],
        "Android": ["android"],
        "React Native": ["react native"],
        "Flutter": ["flutter"],
        "Xamarin": ["xamarin"],
        "Cordova": ["cordova"],
        "Ionic": ["ionic"],
    },
    "embedded_systems": {
        "C": ["c language", "c programming"],
        "RTOS": ["rtos", "real-time operating system"],
        "ARM": ["arm"],
        "FPGA": ["fpga"],
        "Arduino": ["arduino"],
        "Raspberry Pi": ["raspberry pi"],
    },
    "other_technologies": {
        "Linux": ["linux"],
        "Windows": ["windows"],
        "macOS": ["macos", "mac os"],
        "Unix": ["unix"],
        "Nginx": ["nginx"],
        "Apache": ["apache"],
        "Tomcat": ["tomcat"],
        "RabbitMQ": ["rabbitmq"],
        "Memcached": ["memcached"],
        "GraphQL": ["graphql"],
        "REST": ["rest"],
        "XML": ["xml"],
        "JSON": ["json"],
        "YAML": ["yaml"],
    },
}

# Flat dictionary for quick lookups
SKILLS_FLAT = {}
for category, skills in SKILLS_DICTIONARY.items():
    for skill_name, aliases in skills.items():
        for alias in aliases:
            SKILLS_FLAT[alias.lower()] = skill_name

# Comprehensive list of all primary skill names
ALL_SKILLS = list(set(skill_name for skills in SKILLS_DICTIONARY.values() for skill_name in skills.keys()))

# ATS-critical keywords that should appear in resumes for tech roles
ATS_KEYWORDS = {
    "technical": [
        "agile", "api", "architecture", "automation", "backend", "bug", "ci/cd",
        "cloud", "code review", "database", "deployment", "design pattern", "devops",
        "debugging", "docker", "documentation", "frontend", "framework", "full stack",
        "git", "gitlab", "github", "integration", "kubernetes", "microservices",
        "monitoring", "optimization", "performance", "pipeline", "production",
        "python", "java", "javascript", "refactoring", "rest", "scalability",
        "security", "sql", "system design", "testing", "version control",
    ],
    "experience": [
        "designed", "developed", "implemented", "built", "created", "architected",
        "deployed", "optimized", "reduced", "improved", "increased", "enhanced",
        "led", "managed", "mentored", "collaborated", "resolved", "troubleshot",
        "automated", "streamlined", "scaled", "integrated", "migrated", "refactored",
    ],
    "metrics": [
        "performance", "efficiency", "reliability", "availability", "latency",
        "throughput", "uptime", "optimization", "reduction", "improvement",
    ],
}


def get_skill_category(skill_name: str) -> str:
    """Get the category of a skill."""
    skill_name_lower = skill_name.lower()
    for category, skills in SKILLS_DICTIONARY.items():
        for skill, aliases in skills.items():
            if skill.lower() == skill_name_lower or skill_name_lower in [a.lower() for a in aliases]:
                return category
    return "other"


def get_skill_canonical_name(skill_name: str) -> str:
    """Get the canonical name of a skill from an alias."""
    skill_name_lower = skill_name.lower()
    return SKILLS_FLAT.get(skill_name_lower, skill_name)


def is_skill_present(text: str, skill_name: str) -> bool:
    """Check if a skill is mentioned in text."""
    skill_lower = skill_name.lower()
    text_lower = text.lower()

    # Check all aliases for this skill
    for category, skills in SKILLS_DICTIONARY.items():
        for skill, aliases in skills.items():
            if skill.lower() == skill_lower:
                for alias in aliases:
                    if alias.lower() in text_lower:
                        return True
                return False

    # Fallback: direct match
    return skill_lower in text_lower
