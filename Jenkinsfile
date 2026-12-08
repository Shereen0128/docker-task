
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
                echo 'Running application tests...'
                sh 'python3 -m pip install -r requirements.txt pytest'
                sh 'python3 -m pytest -v'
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
