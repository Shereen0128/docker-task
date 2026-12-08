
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
        echo 'Running automated tests...'
        sh 'docker build -f Dockerfile.test -t visitops-test .'
        sh 'docker run --rm visitops-test'
    }
}


        
stage('SonarQube Analysis') {
    steps {
        script {
            def scannerHome = tool 'SonarScanner'

            withSonarQubeEnv('VisitOps-SonarQube') {
                sh "${scannerHome}/bin/sonar-scanner"
            }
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
                sh 'docker compose up -d redis web'
            }
        }
    }
}
