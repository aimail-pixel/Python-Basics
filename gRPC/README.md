# gRPC example

This example uses Protocol Buffers to define a gRPC service with two unary
procedures:

- `GetCurrentTime` returns the server's local time, including its UTC offset.
- `ReverseString` returns the supplied text in reverse order.

From this folder, install the dependencies once:

```console
python -m pip install -r requirements.txt
```

Whenever you change `demo.proto`, regenerate the Python modules from this
folder:

```console
python -m grpc_tools.protoc -I . --python_out=. --grpc_python_out=. demo.proto
```

This updates `demo_pb2.py` and `demo_pb2_grpc.py`. Do not edit these generated
files by hand; make changes in `demo.proto` and run the command again.

In one terminal, start the server:

```console
python server.py
```

In another terminal, call both procedures:

```console
python client.py
```
