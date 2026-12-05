import com.android.apksig.ApkSigner;
import com.android.apksig.ApkVerifier;
import java.io.File;
import java.io.FileInputStream;
import java.security.KeyStore;
import java.security.PrivateKey;
import java.security.cert.X509Certificate;
import java.util.Collections;

/** APK'yı v2 şemasıyla (minSdk 24 = Android 7.0, v2 yeterli) imzalar ve doğrular. Kullanım: ApkSign giriş.apk çıkış.apk anahtar.p12 alias şifre */
public class ApkSign {
  public static void main(String[] a) throws Exception {
    KeyStore ks = KeyStore.getInstance("PKCS12");
    try (FileInputStream in = new FileInputStream(a[2])) { ks.load(in, a[4].toCharArray()); }
    PrivateKey key = (PrivateKey) ks.getKey(a[3], a[4].toCharArray());
    X509Certificate cert = (X509Certificate) ks.getCertificate(a[3]);
    ApkSigner.SignerConfig sc = new ApkSigner.SignerConfig.Builder("CERT", key, Collections.singletonList(cert)).build();
    new ApkSigner.Builder(Collections.singletonList(sc))
        .setInputApk(new File(a[0])).setOutputApk(new File(a[1]))
        .setV1SigningEnabled(false).setV2SigningEnabled(true)
        .setMinSdkVersion(24)
        .build().sign();
    ApkVerifier.Result r = new ApkVerifier.Builder(new File(a[1])).build().verify();
    System.out.println("verified=" + r.isVerified() + " v1=" + r.isVerifiedUsingV1Scheme() + " v2=" + r.isVerifiedUsingV2Scheme());
    if (!r.isVerified()) { System.out.println(r.getErrors()); System.exit(1); }
  }
}
