FROM confluentinc/cp-kafka:7.5.0

USER root

# Install dependencies
RUN yum install -y wget unzip

# Install Terraform
RUN wget https://releases.hashicorp.com/terraform/1.10.5/terraform_1.10.5_linux_amd64.zip && \
    unzip terraform_1.10.5_linux_amd64.zip && \
    mv terraform /usr/local/bin/ && \
    rm terraform_1.10.5_linux_amd64.zip

# Create terraform workspace
RUN mkdir -p /terraform

WORKDIR /terraform

# Keep container running
CMD ["tail", "-f", "/dev/null"]
