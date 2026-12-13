pipeline{
    agent any tools{
        sonar-scanner 'sonar-scanner-3.3.0.1492'
    }
    stages{
        stage('sonarQube Analysis'){
            steps{
                withSonarQubeEnv('sonarqube'){
                    sh 'sonar-scanner -Dsonar.projectKey=python-app -Dsonar.sources=. -Dsonar.host.url=http://34.229.77.14:9000 -Dsonar.login=sqp_91e44381e3c6bbe0dcea7aee8991a8068b409e6c'
                }
            }
        }
    }
}