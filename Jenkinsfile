pipeline {
    agent any

    environment {
        APP_DIR = 'employee-app'  // Adjust if your app code is in a different folder or root (e.g., '.' for root)
        REPORT_DIR = 'reports'
        APP_IMAGE = 'vibhavkhaneja24/employee-management:latest'
        SSH_KEY_CRED_ID = 'ec2-ssh-key' // optional for future use
    }

    options {
        timestamps()
        timeout(time: 30, unit: 'MINUTES')
    }

    stages {

        stage('🔐 Checkout Code') {
            steps {
                git branch: 'main', credentialsId: 'github-creds', url: 'https://github.com/PrinceV007/Enterprise-Pipeline.git'
            }
        }

        stage('✅ Lint & Format') {
            steps {
                dir("${APP_DIR}") {
                    sh '''
                        docker run --rm -v $PWD:/app -w /app python:3.11-slim bash -c "
                            pip install flake8 black &&
                            flake8 . --count --select=E9,F63,F7,F82 --show-source --statistics &&
                            black --check ."
                    '''
                }
            }
        }

        stage('🧪 Run Unit Tests') {
            steps {
                dir("${APP_DIR}") {
                    sh '''
                        docker run --rm -v $PWD:/app -w /app python:3.11 bash -c "
                            pip install -r requirements.txt pytest pytest-cov &&
                            pytest --maxfail=1 --disable-warnings --cov=app --cov-report=xml"
                    '''
                }
            }
        }

        stage('🔎 SonarCloud Scan') {
            steps {
                dir("${APP_DIR}") {
                    withCredentials([string(credentialsId: 'SONAR_TOKEN', variable: 'SONAR_TOKEN')]) {
                        sh '''
                            echo "🔍 Running SonarCloud Scanner..."
                            mkdir -p ../reports
                            docker run --rm \
                              -v "$(pwd):/usr/src" \
                              sonarsource/sonar-scanner-cli:latest \
                              sonar-scanner \
                              -Dsonar.projectKey=employee-management \
                              -Dsonar.organization=yourorgname \
                              -Dsonar.host.url=https://sonarcloud.io \
                              -Dsonar.login=$SONAR_TOKEN \
                              -Dsonar.python.coverage.reportPaths=coverage.xml \
                            | tee ../reports/sonar-report.txt
                        '''
                    }
                }
            }
        }

        stage('🐳 Build & Push Docker Image') {
            steps {
                withCredentials([usernamePassword(credentialsId: 'dockerhub-creds', usernameVariable: 'DOCKERHUB_USERNAME', passwordVariable: 'DOCKERHUB_TOKEN')]) {
                    dir("${APP_DIR}") {
                        script {
                            def tag = sh(script: 'git rev-parse --short HEAD', returnStdout: true).trim()
                            def image = "${DOCKERHUB_USERNAME}/employee-management"

                            sh """
                                echo "$DOCKERHUB_TOKEN" | docker login -u "$DOCKERHUB_USERNAME" --password-stdin
                                docker build -t ${image}:${tag} .
                                docker tag ${image}:${tag} ${image}:latest
                                docker push ${image}:${tag}
                                docker push ${image}:latest
                            """
                        }
                    }
                }
            }
        }

        stage('🔍 Trivy Security Scan') {
            steps {
                sh '''
                    mkdir -p reports
                    docker run --rm -v /var/run/docker.sock:/var/run/docker.sock \
                    -v "$(pwd)/reports:/root/reports" aquasec/trivy:latest \
                    image --exit-code 0 --severity HIGH,CRITICAL --format table ${APP_IMAGE} > reports/trivy-report.txt
                '''
            }
        }

        stage('🚀 Deploy (Local or EC2)') {
            steps {
                dir("${APP_DIR}") {
                    sh '''
                        echo "🚀 Starting container locally..."
                        docker rm -f employee-app || true
                        docker run -d --name employee-app -p 5000:5000 ${APP_IMAGE}
                        sleep 5
                        curl -f http://localhost:5000/health || echo "⚠ Health check failed"
                    '''
                }
            }
        }
    }

    post {
        success {
            emailext (
                subject: "✅ Jenkins Build Successful - ${env.JOB_NAME}",
                body: """
                <p><b>Pipeline Completed Successfully!</b></p>
                <ul>
                    <li>Job: ${env.JOB_NAME}</li>
                    <li>Build: ${env.BUILD_NUMBER}</li>
                    <li>Docker Image: ${env.APP_IMAGE}</li>
                    <li>Status: SUCCESS ✅</li>
                    <li><a href='${env.BUILD_URL}'>View Build Details</a></li>
                </ul>
                """,
                to: 'vibhavhaneja2004@gmail.com'
            )
        }

        failure {
            emailext (
                subject: "❌ Jenkins Build Failed - ${env.JOB_NAME}",
                body: """
                <p><b>Pipeline Failed!</b></p>
                <ul>
                    <li>Job: ${env.JOB_NAME}</li>
                    <li>Build: ${env.BUILD_NUMBER}</li>
                    <li>Status: FAILED ❌</li>
                    <li><a href='${env.BUILD_URL}'>Check Logs Here</a></li>
                </ul>
                """,
                to: 'vibhavhaneja2004@gmail.com'
            )
        }
    }
}
