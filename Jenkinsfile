// CI/CD pipeline with Jenkins
pipeline {
    agent any

    options {
        timestamps()
        disableConcurrentBuilds()
    }

    stages {

        // Stage 1: Install dependencies
        stage('Install') {
            steps {
                sh 'python3 -m venv venv'
                sh 'venv/bin/pip install -r requirements.txt -r requirements-dev.txt'
            }
        }

        // Stage 2: Train the ML model
        stage('Train') {
            steps {
                sh 'venv/bin/python train_ci.py'
            }
        }

        // Stage 3: Run automatic tests
        stage('Tests') {
            steps {
                sh 'venv/bin/pytest test_ci.py -v --junitxml=report.xml'
            }

            post {
                always {
                    junit 'report.xml'
                }
            }
        }

        // Stage 4: Build the Docker image
        stage('Docker image') {
            steps {
                sh 'docker build -t churn-api:$BUILD_NUMBER .'
            }
        }

        // Stage 5: Publish the image to GHCR
        stage('Publish to GHCR') {

            // Publish only from develop
            when {
                branch 'develop'
            }

            steps {
                withCredentials([
                    usernamePassword(
                        credentialsId: 'github-pat',
                        usernameVariable: 'GH_USER',
                        passwordVariable: 'GH_TOKEN'
                    )
                ]) {
                    sh '''
                        set +x

                        printf '%s' "$GH_TOKEN" | docker login ghcr.io -u "$GH_USER" --password-stdin

                        OWNER=$(echo "$GH_USER" | tr '[:upper:]' '[:lower:]')

                        IMAGE=ghcr.io/$OWNER/churn-api:jenkins-$BUILD_NUMBER

                        docker tag "churn-api:$BUILD_NUMBER" "$IMAGE"

                        docker push "$IMAGE"
                    '''
                }
            }

            post {
                always {
                    sh 'docker logout ghcr.io'
                }
            }
        }
    }

    post {
        success {
            echo "Pipeline completed successfully"
        }

        failure {
            echo "Pipeline failed: open the log of the red stage"
        }
    }
}