import grpc
from concurrent import futures
import time

import add_pb2
import add_pb2_grpc

class AdderServicer(add_pb2_grpc.AdderServicer):
    def Add(self, request, context):
        return add_pb2.AddReply(result=request.a + request.b)

def serve():
    server = grpc.server(futures.ThreadPoolExecutor(max_workers=10))
    add_pb2_grpc.add_AdderServicer_to_server(AdderServicer(), server)
    server.add_insecure_port("[::]:50051")
    server.start()
    print("gRPC server running on port 50051...")
    try:
        while True:
            time.sleep(86400)
    except KeyboardInterrupt:
        server.stop(0)

if __name__ == "__main__":
    serve()
