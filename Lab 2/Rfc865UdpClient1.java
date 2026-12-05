import java.io.IOException;
import java.net.DatagramPacket;
import java.net.DatagramSocket;
import java.net.InetAddress;
import java.net.SocketTimeoutException;
import java.nio.charset.StandardCharsets;

/*
 * Name: LAKSHITA SWETA D/O KATHIRESAN
 * Group: SCSJ
 * IP Address: 10.91.47.85
 */

public class Rfc865UdpClient1 {
    private static final String SERVER_IP = "10.96.189.96";
    private static final int SERVER_PORT = 17;
    private static final int TIMEOUT_MS = 5000;

    public static void main(String[] args) {
        /*
         * Verify this value by running ipconfig.
         * Replace it if your current IPv4 address is different.
         */
        String clientIpAddress = "10.91.47.85";
        String message =
                "LAKSHITA SWETA D/O KATHIRESAN, SCSJ, "
                + clientIpAddress;

        byte[] requestData =
                message.getBytes(StandardCharsets.UTF_8);

        try (DatagramSocket socket = new DatagramSocket()) {
            socket.setSoTimeout(TIMEOUT_MS);

            InetAddress serverAddress =
                    InetAddress.getByName(SERVER_IP);

            DatagramPacket request = new DatagramPacket(
                    requestData,
                    requestData.length,
                    serverAddress,
                    SERVER_PORT
            );

            System.out.println("Sending to "
                    + SERVER_IP + ":" + SERVER_PORT);
            System.out.println("Message: " + message);

            socket.send(request);

            byte[] responseData = new byte[512];

            DatagramPacket response = new DatagramPacket(
                    responseData,
                    responseData.length
            );

            socket.receive(response);

            String quote = new String(
                    response.getData(),
                    response.getOffset(),
                    response.getLength(),
                    StandardCharsets.UTF_8
            );

            System.out.println("Quote of the Day:");
            System.out.println(quote);

        } catch (SocketTimeoutException e) {
            System.err.println(
                    "No response received from "
                    + SERVER_IP + ":" + SERVER_PORT
            );
        } catch (IOException e) {
            System.err.println(
                    "Network error: " + e.getMessage()
            );
        }
    }
}