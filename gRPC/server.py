from concurrent import futures
from datetime import datetime

import grpc

import demo_pb2
import demo_pb2_grpc


class DemoService(demo_pb2_grpc.DemoServiceServicer):
    def GetCurrentTime(self, request, context):
        return demo_pb2.TimeReply(
            current_time=datetime.now().astimezone().isoformat(timespec="seconds")
        )

    def ReverseString(self, request, context):
        return demo_pb2.ReverseReply(reversed_text=request.text[::-1])


def main():
    server = grpc.server(futures.ThreadPoolExecutor(max_workers=10))
    demo_pb2_grpc.add_DemoServiceServicer_to_server(DemoService(), server)
    if server.add_insecure_port("127.0.0.1:50051") == 0:
        raise RuntimeError("Could not bind gRPC server to 127.0.0.1:50051")
    server.start()
    print("gRPC server listening on 127.0.0.1:50051. Press Ctrl+C to stop.")

    try:
        server.wait_for_termination()
    except KeyboardInterrupt:
        server.stop(grace=0).wait()


if __name__ == "__main__":
    main()
