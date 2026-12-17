
pipeline {
    agent {
        label 'linux-agent'
    }

    environment {
        VENV_PATH = '.venv'
        PYTHONPATH = '.'
    }

    stages {

        stage('Clone the code') {
            steps {
                git branch: 'main',
                    url: 'https://github.com/josephkarthik/jenkins-python.git'
            }
        }

        stage('Check Python') {
            steps {
                sh '''
                    python3 --version
                    which python3
                '''
            }
        }

        stage('Setup Virtual Environment') {
            steps {
                sh '''
                    python3 -m venv ${VENV_PATH}

                    . ${VENV_PATH}/bin/activate

                    python -m pip install --upgrade pip
                    pip install -r requirements.txt
                    pip install flake8 pytest pytest-cov
                '''
            }
        }

        stage('Review code') {
            steps {
                sh '''
                    . ${VENV_PATH}/bin/activate

                    flake8 backend/ tests/
                '''
            }
        }

        stage('Test the code') {
            steps {
                sh '''
                    . ${VENV_PATH}/bin/activate

                    mkdir -p reports

                    pytest tests/ \
                        --junitxml=reports/test-results.xml \
                        --cov=backend \
                        --cov-report=xml
                '''
            }
        }

        stage('Archive Reports') {
            steps {
                junit 'reports/test-results.xml'

                archiveArtifacts(
                    artifacts: 'coverage.xml',
                    allowEmptyArchive: true
                )
            }
        }
    }

    post {
        always {
            echo 'Pipeline execution completed'
        }

        success {
            echo 'BUILD SUCCESS!'
        }

        failure {
            echo 'BUILD FAILED! Check Console Output.'
        }
    }
}
