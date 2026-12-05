import java.io.IOException;
import java.net.DatagramPacket;
import java.net.DatagramSocket;
import java.net.SocketException;
import java.nio.charset.StandardCharsets;

public class Rfc865UdpServer1 {
    private static final int SERVER_PORT = 5000;

    public static void main(String[] args) {
        byte[] receiveBuffer = new byte[512];

        try (DatagramSocket socket =
                     new DatagramSocket(SERVER_PORT)) {

            System.out.println(
                    "RFC 865 UDP server running on port "
                    + SERVER_PORT
            );

            while (true) {
                DatagramPacket request = new DatagramPacket(
                        receiveBuffer,
                        receiveBuffer.length
                );

                socket.receive(request);

                String received = new String(
                        request.getData(),
                        request.getOffset(),
                        request.getLength(),
                        StandardCharsets.UTF_8
                );

                System.out.println(
                        "Received from "
                        + request.getAddress().getHostAddress()
                        + ":"
                        + request.getPort()
                        + " -> "
                        + received
                );

                String quote =
                        "The network is the computer.";

                byte[] replyData =
                        quote.getBytes(StandardCharsets.UTF_8);

                DatagramPacket reply = new DatagramPacket(
                        replyData,
                        replyData.length,
                        request.getAddress(),
                        request.getPort()
                );

                socket.send(reply);

                System.out.println("Quote sent.");
            }

        } catch (SocketException e) {
            System.err.println(
                    "Could not open UDP port "
                    + SERVER_PORT + ": "
                    + e.getMessage()
            );
        } catch (IOException e) {
            System.err.println(
                    "UDP communication error: "
                    + e.getMessage()
            );
        }
    }
}