"""
Example test cases demonstrating the NLP microservice functionality.
Run this after the service is started to verify operations.
"""

import requests
import json
from typing import Dict, Any

BASE_URL = "http://localhost:8000/api/v1"

# Sample data for testing
SAMPLE_RESUME = """
Senior Backend Engineer
San Francisco, CA | 8 years experience

PROFESSIONAL SUMMARY
Senior Backend Engineer with 8 years of experience building scalable distributed systems.
Strong expertise in Python, microservices architecture, and cloud technologies.
Proven track record of leading engineering teams and delivering high-impact projects.

TECHNICAL SKILLS
Languages: Python, JavaScript, SQL, Bash
Frameworks: Django, Flask, FastAPI, Spring Boot
Databases: PostgreSQL, MongoDB, Redis
Cloud: AWS (EC2, S3, Lambda, RDS), Google Cloud
DevOps: Docker, CI/CD pipelines, Jenkins, GitLab CI
Tools: Git, Linux, Kubernetes basics, Apache Kafka

PROFESSIONAL EXPERIENCE

Senior Backend Engineer | Tech Company Inc. | 2019 - Present
- Architected and deployed 15+ microservices handling 5M requests/day
- Optimized database queries reducing latency from 800ms to 150ms
- Led team of 5 engineers, mentored 3 junior developers
- Implemented event-driven architecture with Apache Kafka
- Designed and implemented Redis caching layer, improving performance by 40%

Backend Engineer | StartupXYZ | 2016 - 2019
- Developed REST APIs using Django and Flask handling millions of requests
- Built real-time features using WebSocket connections
- Implemented PostgreSQL database schemas for complex applications
- Set up CI/CD pipeline with Jenkins reducing deployment time from 2 hours to 15 minutes
- Containerized applications using Docker

Junior Developer | TechCorp | 2015 - 2016
- Developed web applications using Python and JavaScript
- Maintained and optimized legacy SQL databases
- Participated in code reviews and technical discussions

EDUCATION
Bachelor of Science in Computer Science
University of Technology, 2015

CERTIFICATIONS
AWS Solutions Architect Associate
Docker Certified Associate
"""

SAMPLE_JOB_DESCRIPTION = """
Senior Backend Engineer - Distributed Systems

Location: San Francisco, CA (Remote OK)
Salary: $150K - $220K

About the Role
We are seeking a Senior Backend Engineer to lead our infrastructure and distributed systems initiatives.
You will architect and maintain systems handling millions of requests daily while mentoring junior engineers.

Required Skills
- 5+ years of backend development experience
- Proficiency in Python or Java
- Strong understanding of microservices architecture
- Experience with Docker and Kubernetes
- PostgreSQL or similar relational database expertise
- AWS or Google Cloud platform experience
- CI/CD and DevOps practices
- Leadership and mentoring abilities

Preferred Skills
- gRPC and Protocol Buffers experience
- Terraform or Infrastructure as Code
- Apache Kafka or event streaming platforms
- Performance optimization and profiling
- System design and scalability expertise
- GraphQL experience
- Distributed transaction handling

Key Responsibilities
- Design and implement scalable backend services
- Mentor and lead team of 4-6 engineers
- Optimize system performance and reliability
- Implement CI/CD pipelines and automation
- Participate in architecture discussions
- Conduct technical interviews and code reviews
- Handle on-call responsibilities for production systems

Nice to Have
- Experience with machine learning pipelines
- OSS contributions
- Conference speaking experience
- Multi-region deployment experience
"""

# Color codes for terminal output
class Colors:
    HEADER = '\033[95m'
    OKBLUE = '\033[94m'
    OKCYAN = '\033[96m'
    OKGREEN = '\033[92m'
    WARNING = '\033[93m'
    FAIL = '\033[91m'
    ENDC = '\033[0m'
    BOLD = '\033[1m'
    UNDERLINE = '\033[4m'


def print_header(text: str) -> None:
    """Print a formatted header."""
    print(f"\n{Colors.HEADER}{Colors.BOLD}{'='*70}{Colors.ENDC}")
    print(f"{Colors.HEADER}{Colors.BOLD}{text}{Colors.ENDC}")
    print(f"{Colors.HEADER}{Colors.BOLD}{'='*70}{Colors.ENDC}\n")


def print_success(text: str) -> None:
    """Print success message."""
    print(f"{Colors.OKGREEN}✓ {text}{Colors.ENDC}")


def print_error(text: str) -> None:
    """Print error message."""
    print(f"{Colors.FAIL}✗ {text}{Colors.ENDC}")


def print_info(text: str) -> None:
    """Print info message."""
    print(f"{Colors.OKCYAN}ℹ {text}{Colors.ENDC}")


def test_health_check() -> bool:
    """Test the health check endpoint."""
    print_header("Test 1: Health Check")

    try:
        response = requests.get(f"{BASE_URL}/health", timeout=5)
        if response.status_code == 200:
            data = response.json()
            print_success(f"Health check passed")
            print(f"  Status: {data.get('status')}")
            print(f"  Model Loaded: {data.get('model_loaded')}")
            print(f"  Version: {data.get('version')}")
            return True
        else:
            print_error(f"Health check failed with status {response.status_code}")
            return False
    except Exception as e:
        print_error(f"Health check error: {str(e)}")
        return False


def test_keyword_extraction() -> bool:
    """Test keyword extraction."""
    print_header("Test 2: Keyword Extraction")

    try:
        payload = {"text": SAMPLE_RESUME}
        response = requests.post(f"{BASE_URL}/extract-keywords", json=payload, timeout=10)

        if response.status_code == 200:
            data = response.json()
            keywords = data.get("keywords", [])
            categories = data.get("categories", {})

            print_success("Keyword extraction successful")
            print(f"  Total keywords found: {len(keywords)}")
            print(f"  Keywords: {', '.join(keywords[:10])}")
            print(f"\n  Categories found:")
            for category, items in categories.items():
                if items:
                    print(f"    - {category}: {', '.join(items[:5])}")
            return True
        else:
            print_error(f"Keyword extraction failed with status {response.status_code}")
            return False
    except Exception as e:
        print_error(f"Keyword extraction error: {str(e)}")
        return False


def test_semantic_similarity() -> bool:
    """Test semantic similarity."""
    print_header("Test 3: Semantic Similarity")

    test_cases = [
        {
            "name": "High Similarity",
            "text1": "Built microservices with Docker and Kubernetes",
            "text2": "Experience containerizing distributed applications with orchestration",
        },
        {
            "name": "Moderate Similarity",
            "text1": "Optimized database performance with query tuning",
            "text2": "Improved PostgreSQL throughput with indexing strategies",
        },
        {
            "name": "Low Similarity",
            "text1": "Played competitive chess tournaments",
            "text2": "Cloud infrastructure management",
        },
    ]

    all_passed = True
    for test_case in test_cases:
        try:
            payload = {
                "text1": test_case["text1"],
                "text2": test_case["text2"],
            }
            response = requests.post(f"{BASE_URL}/semantic-similarity", json=payload, timeout=10)

            if response.status_code == 200:
                data = response.json()
                score = data.get("similarity_score", 0)
                explanation = data.get("explanation", "")
                print_info(f"{test_case['name']}")
                print(f"  Score: {score:.2f}")
                print(f"  Explanation: {explanation}\n")
            else:
                print_error(f"{test_case['name']} - Status {response.status_code}")
                all_passed = False
        except Exception as e:
            print_error(f"{test_case['name']} - Error: {str(e)}")
            all_passed = False

    if all_passed:
        print_success("All semantic similarity tests completed")

    return all_passed


def test_full_analysis() -> bool:
    """Test full resume-to-JD analysis."""
    print_header("Test 4: Full Resume-to-Job Description Analysis")

    try:
        payload = {
            "resume_text": SAMPLE_RESUME,
            "job_description_text": SAMPLE_JOB_DESCRIPTION,
        }
        response = requests.post(f"{BASE_URL}/analyze", json=payload, timeout=30)

        if response.status_code == 200:
            data = response.json()

            # Overall Match Score
            print_success("Analysis completed successfully")
            overall_score = data.get("overall_match_score", 0)
            ats_score = data.get("ats_score", 0)
            print(f"\n  Overall Match Score: {overall_score:.1f}/100")
            print(f"  ATS Score: {ats_score:.1f}/100")

            # Matched Skills
            matched = data.get("keyword_matches", [])
            print(f"\n  {Colors.OKGREEN}Matched Skills ({len(matched)}):{Colors.ENDC}")
            for skill in matched[:8]:
                print(f"    ✓ {skill}")

            # Missing Keywords
            missing = data.get("missing_keywords", [])
            print(f"\n  {Colors.WARNING}Missing Keywords ({len(missing)}):{Colors.ENDC}")
            for keyword in missing[:5]:
                print(f"    ✗ {keyword}")

            # Skill Gaps
            gaps = data.get("skill_gaps", [])
            print(f"\n  {Colors.FAIL}Skill Gaps ({len(gaps)}):{Colors.ENDC}")
            for gap in gaps[:3]:
                importance = gap.get("importance", "unknown").upper()
                skill = gap.get("skill_name", "unknown")
                print(f"    • {skill} [{importance}]")

            # Semantic Matches
            semantic = data.get("semantic_matches", [])
            if semantic:
                print(f"\n  {Colors.OKCYAN}Semantic Matches ({len(semantic)}):{Colors.ENDC}")
                for match in semantic[:2]:
                    resume_term = match.get("resume_term", "")
                    jd_term = match.get("jd_term", "")
                    score = match.get("similarity_score", 0)
                    print(f"    • '{resume_term}' ≈ '{jd_term}' ({score:.2f})")

            # Action Plan
            actions = data.get("action_plan", [])
            print(f"\n  {Colors.BOLD}Action Plan ({len(actions)} items):{Colors.ENDC}")
            for action in actions[:3]:
                priority = action.get("priority", "").upper()
                category = action.get("category", "")
                action_text = action.get("action", "")
                priority_color = (
                    Colors.FAIL if priority == "HIGH"
                    else Colors.WARNING if priority == "MEDIUM"
                    else Colors.OKGREEN
                )
                print(f"    {priority_color}[{priority}]{Colors.ENDC} ({category})")
                print(f"      → {action_text}")

            return True
        else:
            print_error(f"Analysis failed with status {response.status_code}")
            print(response.text)
            return False
    except Exception as e:
        print_error(f"Analysis error: {str(e)}")
        return False


def run_all_tests() -> None:
    """Run all tests."""
    print(f"\n{Colors.BOLD}{Colors.OKBLUE}")
    print("╔════════════════════════════════════════════════════════════════════╗")
    print("║     Resume-to-Job-Description Gap Analyzer - API Test Suite       ║")
    print("╚════════════════════════════════════════════════════════════════════╝")
    print(f"{Colors.ENDC}")

    results = []

    # Check if service is running
    print_header("Pre-flight Check: Service Availability")
    try:
        response = requests.get(f"{BASE_URL}/health", timeout=5)
        print_success(f"Service is running at {BASE_URL}")
    except requests.exceptions.ConnectionError:
        print_error(f"Cannot connect to service at {BASE_URL}")
        print_info("Make sure the service is running: python -m uvicorn app.main:app --reload")
        return
    except Exception as e:
        print_error(f"Connection error: {str(e)}")
        return

    # Run tests
    results.append(("Health Check", test_health_check()))
    results.append(("Keyword Extraction", test_keyword_extraction()))
    results.append(("Semantic Similarity", test_semantic_similarity()))
    results.append(("Full Analysis", test_full_analysis()))

    # Summary
    print_header("Test Summary")
    passed = sum(1 for _, result in results if result)
    total = len(results)

    for test_name, result in results:
        status = f"{Colors.OKGREEN}PASS{Colors.ENDC}" if result else f"{Colors.FAIL}FAIL{Colors.ENDC}"
        print(f"  {test_name}: {status}")

    print(f"\n  {Colors.BOLD}Total: {passed}/{total} tests passed{Colors.ENDC}\n")

    if passed == total:
        print(f"{Colors.OKGREEN}{Colors.BOLD}All tests passed! ✓{Colors.ENDC}\n")
    else:
        print(f"{Colors.WARNING}{Colors.BOLD}Some tests failed. Check the output above.{Colors.ENDC}\n")


if __name__ == "__main__":
    run_all_tests()
