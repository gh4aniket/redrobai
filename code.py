import csv
from collections import Counter
import math

Define the skill aliases dictionary
SKILL_ALIASES = {
    # Languages
    "python": "python",
    "pyhton": "python",
    "java": "java",
    "javascript": "javascript",
    "javascrpit": "javascript",
    "js": "javascript",
    "typescript": "typescript",
    "typescrpit": "typescript",
    "c++": "cpp",
    "cpp": "cpp",
    "r": "r",
    "kotlin": "kotlin",
    # ML / Data
    "machinelearning": "machine_learning",
    "machine learning": "machine_learning",
    "ml": "machine_learning",
    "sklearn": "machine_learning",
    "deeplearning": "deep_learning",
    "deep learning": "deep_learning",
    "deep-learning": "deep_learning",
    "tensorflow": "tensorflow",
    "pytorch": "pytorch",
    "keras": "keras",
    "nlp": "nlp",
    "bert": "bert",
    "xgboost": "xgboost",
    "feature engineering": "feature_engineering",
    "statistics": "statistics",
    "stats": "statistics",
    "regression": "regression",
    "clustering": "clustering",
    "data-viz": "data_visualization",
    "data visualization": "data_visualization",
    "data viz": "data_visualization",
    "matplotlib": "data_visualization",
    "tableau": "data_visualization",
    "power-bi": "data_visualization",
    "power bi": "data_visualization",
    "powerbi": "data_visualization",
    "pandas": "pandas",
    "numpy": "numpy",
    # Web — Frontend
    "react": "react",
    "reacts": "react",
    "reactjs": "react",
    "vue": "vue",
    "vue.js": "vue",
    "vuejs": "vue",
    "redux": "redux",
    "tailwind": "tailwind",
    "html/css": "html_css",
    "html css": "html_css",
    "html": "html_css",
    "css": "html_css",
    "jest": "jest",
    "graphql": "graphql",
    # Web — Backend
    "node.js": "nodejs",
    "nodejs": "nodejs",
    "node js": "nodejs",
    "flask": "flask",
    "spring boot": "spring_boot",
    "springboot": "spring_boot",
    "rest api": "rest_api",
    "rest": "rest_api",
    "restapi": "rest_api",
    "microservices": "microservices",
    # Databases
    "sql": "sql",
    "mysql": "mysql",
    "mysq": "mysql",
    "postgresql": "postgresql",
    "postgres": "postgresql",
    "mongodb": "mongodb",
    "redis": "redis",
    # DevOps / Cloud
    "docker": "docker",
    "kubernetes": "kubernetes",
    "kubernates": "kubernetes",
    "k8s": "kubernetes",
    "ci/cd": "ci_cd",
    "cicd": "ci_cd",
    "ci cd": "ci_cd",
    "aws": "aws",
    # Mobile
    "android": "android",
    "firebase": "firebase",
    # CS Fundamentals
    "algorithms": "algorithms",
    "algoritms": "algorithms",
    "data structure": "data_structures",
    "data structures": "data_structures",
    "competitive programming": "competitive_programming",
    # Design
    "ui/ux": "ui_ux",
    "ui ux": "ui_ux",
    "figma": "figma",
}

Function to apply skill aliases to normalized skills
def applyskillaliases(normalized_skills):
    aliased_skills = []
    for skill in normalized_skills:
        aliasedskill = SKILLALIASES.get(skill, skill)
        aliasedskills.append(aliasedskill)
    return aliased_skills

Function to normalize skills
def normalizeskills(rawskills):
    # For simplicity, assume this function splits the raw skills into individual skills
    # and converts them to lowercase
    return raw_skills.lower().split(',')

Read resume.csv and normalize skills
resumes = {}
with open('resume.csv', 'r') as file:
    reader = csv.DictReader(file)
    for row in reader:
        id = row['ID']
        candidate = row['Candidate']
        raw_skills = row['Raw Skills']
        background = row['Background']
        normalizedskills = normalizeskills(raw_skills)
        aliasedskills = applyskillaliases(normalizedskills)
        resumes[id] = {
            'Candidate': candidate,
            'Normalized Skills': normalized_skills,
            'Aliased Skills': aliased_skills,
            'Background': background
        }

Read job_description.csv and normalize skills
job_descriptions = {}
with open('job_description.csv', 'r') as file:
    reader = csv.DictReader(file)
    for row in reader:
        jd = row['JD']
        company = row['Company']
        role = row['Role']
        required_skills = row['Required Skills']
        preferred_skills = row['Preferred Skills']
        normalizedrequiredskills = normalizeskills(requiredskills)
        normalizedpreferredskills = normalizeskills(preferredskills)
        aliasedrequiredskills = applyskillaliases(normalizedrequiredskills)
        aliasedpreferredskills = applyskillaliases(normalizedpreferredskills)
        job_descriptions[jd] = {
            'Company': company,
            'Role': role,
            'Normalized Required Skills': normalizedrequiredskills,
            'Aliased Required Skills': aliasedrequiredskills,
            'Normalized Preferred Skills': normalizedpreferredskills,
            'Aliased Preferred Skills': aliasedpreferredskills
        }

Construct vocabulary from aliased skills
vocabulary = set()
for resume in resumes.values():
    vocabulary.update(resume['Aliased Skills'])
for job in job_descriptions.values():
    vocabulary.update(job['Aliased Required Skills'])
    vocabulary.update(job['Aliased Preferred Skills'])

Sort vocabulary alphabetically
vocabulary = sorted(list(vocabulary))

print("Vocabulary:")
print(vocabulary)

Calculate document frequency (DF) for each skill in the vocabulary
document_frequencies = {}
for skill in vocabulary:
    df = 0
    for resume in resumes.values():
        if skill in resume['Aliased Skills']:
            df += 1
    for job in job_descriptions.values():
        if skill in job['Aliased Required Skills'] or skill in job['Aliased Preferred Skills']:
            df += 1
    document_frequencies[skill] = df

Calculate TF-IDF for each resume
resumetfidfvectors = []
for resume in resumes.values():
    tfidf_vector = []
    for skill in vocabulary:
        # Calculate term frequency (TF)
        tf = resume['Aliased Skills'].count(skill) / len(resume['Aliased Skills'])
        
        # Calculate inverse document frequency (IDF)
        idf = math.log((len(resumes) + len(jobdescriptions)) / (documentfrequencies[skill] + 1))
        
        # Calculate TF-IDF
        tfidf = tf * idf
        tfidf_vector.append(tfidf)
    resumetfidfvectors.append(tfidf_vector)

Calculate TF-IDF for each job description
jobdescriptiontfidf_vectors = []
for job in job_descriptions.values():
    requiredtfidfvector = []
    preferredtfidfvector = []
    for skill in vocabulary:
        # Calculate term frequency (TF) for required skills
        tf_required = job['Aliased Required Skills'].count(skill) / len(job['Aliased Required Skills'])
        
        # Calculate inverse document frequency (IDF)
        idf = math.log((len(resumes) + len(jobdescriptions)) / (documentfrequencies[skill] + 1))
        
        # Calculate TF-IDF for required skills
        tfidfrequired = tfrequired * idf
        requiredtfidfvector.append(tfidf_required)
        
        # Calculate term frequency (TF) for preferred skills
        tf_preferred = job['Aliased Preferred Skills'].count(skill) / len(job['Aliased Preferred Skills'])
        
        # Calculate TF-IDF for preferred skills
        tfidfpreferred = tfpreferred * idf
        preferredtfidfvector.append(tfidf_preferred)
    jobdescriptiontfidfvectors.append((requiredtfidfvector, preferredtfidf_vector))

Create binary vectors for job descriptions
jobdescriptionbinary_vectors = []
for job in job_descriptions.values():
    binary_vector = [1 if skill in job['Aliased Required Skills'] or skill in job['Aliased Preferred Skills'] else 0 for skill in vocabulary]
    jobdescriptionbinaryvectors.append(binaryvector)

Calculate cosine similarity between resumes and job descriptions
cosine_similarities = []
for i, resumetfidfvector in enumerate(resumetfidfvectors):
    resumecosinesimilarities = []
    for j, jobdescriptionbinaryvector in enumerate(jobdescriptionbinaryvectors):
        # Calculate dot product
        dotproduct = sum(a * b for a, b in zip(resumetfidfvector, jobdescriptionbinaryvector))
        
        # Calculate Euclidean norm of resume TF-IDF vector
        resumenorm = math.sqrt(sum(a  2 for a in resumetfidf_vector))
        
        # Calculate Euclidean norm of job description binary vector
        jobnorm = math.sqrt(sum(a  2 for a in jobdescriptionbinaryvector))
        
        # Calculate cosine similarity
        cosinesimilarity = dotproduct / (resumenorm  jobnorm) if resumenorm  jobnorm != 0 else 0
        
        resumecosinesimilarities.append((j, cosine_similarity))
    cosinesimilarities.append(resumecosine_similarities)

Print top 3 candidates per job description
for i, job in enumerate(job_descriptions.values()):
    print(f"JD-{i+1} — {job['Company']} ({job['Role']})")
    top_candidates = []
    for j, resume in enumerate(resumes.values()):
        cosinesimilarity = cosinesimilarities[j][i][1]
        topcandidates.append((resume['Candidate'], cosinesimilarity))
    top_candidates.sort(key=lambda x: x[1], reverse=True)
    top3candidates = top_candidates[:3]
    print(', '.join(f"{candidate}({cosinesimilarity:.4f})" for candidate, cosinesimilarity in top3candidates))
    print()