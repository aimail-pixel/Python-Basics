import grpc
from google.protobuf.empty_pb2 import Empty

import demo_pb2
import demo_pb2_grpc


SERVER_ADDRESS = "127.0.0.1:50051"


def main():
    with grpc.insecure_channel(SERVER_ADDRESS) as channel:
        stub = demo_pb2_grpc.DemoServiceStub(channel)

        time_reply = stub.GetCurrentTime(Empty())
        print(f"Server time: {time_reply.current_time}")

        text = input("Enter text to reverse: ")
        reverse_reply = stub.ReverseString(demo_pb2.ReverseRequest(text=text))
        print(f"Reversed text: {reverse_reply.reversed_text}")


if __name__ == "__main__":
    main()
