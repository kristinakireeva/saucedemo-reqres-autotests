pipeline {
    agent any

    environment {
        CI = 'true'
    }

    stages {
        stage('Run Tests') {
            steps {
                sh 'pytest --alluredir=allure-results || true'
            }
        }
    }

    post {
        always {
            allure([
                includeProperties: false,
                jdk: '',
                properties: [],
                reportBuildPolicy: 'ALWAYS',
                results: [[path: 'allure-results']]
            ])
        }
    }
}
