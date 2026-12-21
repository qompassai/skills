public class ProcessRunner {
  public String run(String userCommand) throws Exception {
    Process p = new ProcessBuilder("bash", "-c", userCommand).start();
    return new String(p.getInputStream().readAllBytes());
  }
}
