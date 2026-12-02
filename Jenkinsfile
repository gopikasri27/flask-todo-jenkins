
pipeline {
    agent any

    stages {
        stage('Checkout') {
            steps {
                echo 'Checking out Flask Todo project'
                checkout scm
            }
        }

        stage('Install Dependencies') {
            steps {
                sh '''
                    python3 --version
                    python3 -m venv venv
                    . venv/bin/activate
                    pip install -r requirements.txt
                '''
            }
        }

        stage('Run Tests') {
            steps {
                sh '''
                    . venv/bin/activate
                    pytest -v
                '''
            }
        }

        stage('Build Docker Image') {
            steps {
                sh 'docker build -t gops27/flask-todo:1.0 .'
            }
        }
    }
}
