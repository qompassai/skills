import java.io.*;
public class UploadLoader {
  public Object load(byte[] bytes) throws Exception {
    return new ObjectInputStream(new ByteArrayInputStream(bytes)).readObject();
  }
}
