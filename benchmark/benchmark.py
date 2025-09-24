import time
import requests
import grpc
import add_pb2, add_pb2_grpc

N = 1000  # jumlah request untuk benchmark

def benchmark_rest():
    url = "http://rest_server:8000/add"
    start = time.time()
    for i in range(N):
        requests.post(url, json={"a": 1, "b": 2})
    end = time.time()
    return end - start

def benchmark_grpc():
    channel = grpc.insecure_channel("grpc_server:50051")
    stub = add_pb2_grpc.AdderStub(channel)
    start = time.time()
    for i in range(N):
        stub.Add(add_pb2.AddRequest(a=1, b=2))
    end = time.time()
    return end - start

if __name__ == "__main__":
    print("Starting benchmark...")
    t_rest = benchmark_rest()
    print(f"REST API total time: {t_rest:.4f} sec ({N/t_rest:.2f} req/s)")

    t_grpc = benchmark_grpc()
    print(f"gRPC total time: {t_grpc:.4f} sec ({N/t_grpc:.2f} req/s)")
