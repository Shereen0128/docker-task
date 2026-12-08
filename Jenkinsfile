
pipeline {
    agent any

    stages {
        stage('Build') {
            steps {
                echo 'Building VisitOps Docker image...'
                sh 'docker build -t visitops-web:latest .'
            }
        }

        
stage('Test') {
    steps {
        echo 'Running application tests in Python container...'
        sh '''
            docker run --rm \
              -v "$WORKSPACE:/app" \
              -w /app \
              python:3.12-slim \
              sh -c "pip install --no-cache-dir -r requirements.txt pytest && python -m pytest -v"
        '''
    }
}

        stage('SonarQube Analysis') {
            steps {
                withSonarQubeEnv('VisitOps-SonarQube') {
                    sh '${tool "SonarScanner"}/bin/sonar-scanner'
                }
            }
        }

        stage('Security Scan') {
            steps {
                sh 'docker run --rm -v /var/run/docker.sock:/var/run/docker.sock aquasec/trivy:latest image --ignore-unfixed visitops-web:latest'
            }
        }

        stage('Deploy') {
            steps {
                echo 'Deploying VisitOps...'
                sh 'docker compose up -d'
            }
        }
    }
}
