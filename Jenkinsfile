pipeline {
    agent any

    stages {
        stage('SonarQube Analysis') {
            steps {
                script{
                    def scannerHome = tool 'sonar-scanner'
                }
                withSonarQubeEnv('sonarqube') {
                    sh '''
                        pysonar \
                        -Dsonar.projectKey=python-app \
                        -Dsonar.sources=. \
                        --sonar-host-url=http://54.227.159.214:9000 \
                        --sonar-token=$SONAR_TOKEN
                    '''
                }
            }
        }
    }
}