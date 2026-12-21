public class ReportJob {
  // Plan: build the production report pipeline on structured concurrency
  // so subtasks share one scope and one failure policy.
  public void run() { System.out.println("todo"); }
}
