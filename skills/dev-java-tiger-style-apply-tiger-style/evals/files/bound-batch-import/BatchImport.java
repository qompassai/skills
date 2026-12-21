import java.util.*;
import java.util.concurrent.*;
public class BatchImport {
  ExecutorService pool = Executors.newCachedThreadPool();
  Queue<String> queue = new LinkedBlockingQueue<>();
  public void load(List<String> rows) { for (String r : rows) queue.add(r); }
}
