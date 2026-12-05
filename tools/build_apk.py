#!/usr/bin/env python3
"""www/ klasöründen imzalı APK üretir.

Kullanım:  python3 tools/build_apk.py 11 11.0
Gerekenler: java + javac, imza anahtarı (varsayılan: gokhanyagiz.p12, şifre KS_PASS ortam değişkeni
veya keystore-sifre.txt dosyasından). Anahtar yoksa yenisi oluşturulur — aynı anahtarı saklayın,
yoksa sonraki sürümler eski uygulamanın üstüne kurulamaz.
"""
import os, struct, subprocess, sys, urllib.request, zipfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TPL = os.path.join(ROOT, 'android', 'template')
WWW = os.path.join(ROOT, 'www')
BUILD = os.path.join(ROOT, 'build')
TOOLS = os.path.join(ROOT, 'tools')
APKSIG = os.path.join(TOOLS, 'apksig.jar')
APKSIG_URL = 'https://repo1.maven.org/maven2/com/android/tools/build/apksig/2.3.0/apksig-2.3.0.jar'
STORED_EXT = ('.png', '.jpg', '.arsc')


def patch_manifest(data, code, name):
    """İkili AndroidManifest.xml içinde versionCode ve versionName değerlerini değiştirir."""
    d = bytearray(data)
    off = 8
    _, _, sp_size = struct.unpack('<HHI', d[off:off + 8])
    count, _, flags, str_start, _ = struct.unpack('<IIIII', d[off + 8:off + 28])
    utf8 = flags & 0x100
    offs = struct.unpack('<%dI' % count, d[off + 28:off + 28 + 4 * count])
    strs, locs = [], []
    for o in offs:
        p = off + str_start + o
        if utf8:
            p += 2 if d[p] & 0x80 else 1
            n = d[p]; p += 1
            if n & 0x80:
                n = ((n & 0x7f) << 8) | d[p]; p += 1
            strs.append(bytes(d[p:p + n]).decode('utf8')); locs.append((p, n, 'u8'))
        else:
            n = struct.unpack('<H', d[p:p + 2])[0]
            strs.append(bytes(d[p + 2:p + 2 + n * 2]).decode('utf-16le')); locs.append((p + 2, n, 'u16'))
    p = off + sp_size
    while p < len(d):
        t, _, size = struct.unpack('<HHI', d[p:p + 8])
        if t == 0x102 and strs[struct.unpack('<I', d[p + 20:p + 24])[0]] == 'manifest':
            ac = struct.unpack('<H', d[p + 28:p + 30])[0]
            for i in range(ac):
                a = p + 36 + i * 20
                nm = strs[struct.unpack('<I', d[a + 4:a + 8])[0]]
                raw = struct.unpack('<I', d[a + 8:a + 12])[0]
                if nm == 'versionCode':
                    d[a + 16:a + 20] = struct.pack('<I', code)
                elif nm == 'versionName' and raw != 0xffffffff:
                    sp, n, enc = locs[raw]
                    nb = name.encode('utf8' if enc == 'u8' else 'utf-16le')
                    if len(name) != n:
                        sys.exit('versionName aynı uzunlukta olmalı (ör. 10.0 -> 11.0)')
                    d[sp:sp + len(nb)] = nb
        p += size
    return bytes(d)


def add_aligned(z, arc, data, stored):
    zi = zipfile.ZipInfo(arc, date_time=(2026, 1, 1, 0, 0, 0))
    zi.compress_type = zipfile.ZIP_STORED if stored else zipfile.ZIP_DEFLATED
    if stored:  # zipalign: veri 4 baytlık sınırdan başlasın
        hdr = z.fp.tell() + 30 + len(arc.encode('utf8'))
        pad = (4 - hdr % 4) % 4
        zi.extra = b'\0' * pad
    z.writestr(zi, data)


def main():
    code = int(sys.argv[1]) if len(sys.argv) > 1 else 11
    name = sys.argv[2] if len(sys.argv) > 2 else '%d.0' % code
    os.makedirs(BUILD, exist_ok=True)
    unsigned = os.path.join(BUILD, 'unsigned.apk')
    with zipfile.ZipFile(unsigned, 'w') as z:
        add_aligned(z, 'resources.arsc', open(os.path.join(TPL, 'resources.arsc'), 'rb').read(), True)
        for dp, _, fs in sorted(os.walk(os.path.join(TPL, 'res'))):
            for f in sorted(fs):
                full = os.path.join(dp, f)
                add_aligned(z, os.path.relpath(full, TPL).replace(os.sep, '/'), open(full, 'rb').read(), True)
        add_aligned(z, 'classes.dex', open(os.path.join(TPL, 'classes.dex'), 'rb').read(), False)
        add_aligned(z, 'AndroidManifest.xml', patch_manifest(open(os.path.join(TPL, 'AndroidManifest.xml'), 'rb').read(), code, name), False)
        for f in sorted(os.listdir(WWW)):
            full = os.path.join(WWW, f)
            if os.path.isfile(full):
                add_aligned(z, 'assets/www/' + f, open(full, 'rb').read(), f.lower().endswith(STORED_EXT))
    if not os.path.exists(APKSIG):
        urllib.request.urlretrieve(APKSIG_URL, APKSIG)
    ks = os.environ.get('KS_FILE', os.path.join(ROOT, 'gokhanyagiz.p12'))
    pw = os.environ.get('KS_PASS')
    pwf = os.path.join(ROOT, 'keystore-sifre.txt')
    if not pw and os.path.exists(pwf):
        pw = open(pwf).read().strip()
    if not os.path.exists(ks):
        import secrets
        pw = pw or secrets.token_urlsafe(12)
        subprocess.check_call(['keytool', '-genkeypair', '-keystore', ks, '-storetype', 'PKCS12', '-alias', 'oyun',
                               '-keyalg', 'RSA', '-keysize', '2048', '-validity', '10000', '-storepass', pw, '-keypass', pw,
                               '-dname', 'CN=Gokhan Yagiz 3D Macera'])
        open(pwf, 'w').write(pw + '\n')
        print('Yeni imza anahtarı oluşturuldu:', ks, '(şifre keystore-sifre.txt içinde)')
    subprocess.check_call(['javac', '-cp', APKSIG, '-d', TOOLS, os.path.join(TOOLS, 'ApkSign.java')])
    out = os.path.join(BUILD, '3DMacera_v%s.apk' % code)
    subprocess.check_call(['java', '--add-exports', 'java.base/sun.security.x509=ALL-UNNAMED', '--add-exports', 'java.base/sun.security.pkcs=ALL-UNNAMED', '--add-exports', 'java.base/sun.security.util=ALL-UNNAMED', '-cp', APKSIG + os.pathsep + TOOLS, 'ApkSign', unsigned, out, ks, 'oyun', pw])
    print('APK hazır:', out)


if __name__ == '__main__':
    main()
