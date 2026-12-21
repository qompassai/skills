public class Order {
  public String id; public long total;
  public Order(String id, long total) { this.id = id; this.total = total; }
  public String findName(Map<String,String> m, String k) { return m.get(k); }
}
