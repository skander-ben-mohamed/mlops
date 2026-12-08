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

      stage('Publish to GHCR') {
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

                # Remove spaces and tabs and convert to lowercase
                OWNER=$(printf '%s' "$GH_USER" | tr -d '[:space:]' | tr '[:upper:]' '[:lower:]')

                # Authenticate to GHCR
                printf '%s' "$GH_TOKEN" | docker login ghcr.io -u "$OWNER" --password-stdin

                # Create the image name
                IMAGE="ghcr.io/$OWNER/churn-api:jenkins-$BUILD_NUMBER"

                echo "Publishing image: $IMAGE"

                # Tag and publish the image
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