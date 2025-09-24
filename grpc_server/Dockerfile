FROM python:3.11-slim
WORKDIR /app
COPY grpc_server.py .
COPY ../add.proto ./ 
RUN pip install grpcio grpcio-tools
RUN python -m grpc_tools.protoc -I. --python_out=. --grpc_python_out=. add.proto
CMD ["python", "grpc_server.py"]
