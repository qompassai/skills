import java.util.concurrent.*;
public class FetchService {
  public String fetchAll(java.util.List<String> urls) throws Exception {
    var pool = Executors.newCachedThreadPool();
    var futures = new java.util.ArrayList<Future<String>>();
    for (String u : urls) futures.add(pool.submit(() -> "ok"));
    return futures.size() + " fetched";
  }
}
