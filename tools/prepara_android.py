"""Personalizza il progetto Android creato da `npx cap add android`.

- permesso di vibrazione
- schermo sempre acceso mentre l'app e' aperta, solo in verticale
- tasti del volume per contare (plugin VolumeTasti)
- firma con chiave fissa presa dal segreto CHIAVE_FIRMA del repository: ogni nuova
  versione si installa sopra la precedente senza perdere i conteggi salvati
- numero di versione (da package.json e dal numero di compilazione)
- icone e schermata di avvio

Uso:  python3 tools/prepara_android.py
"""
import base64
import glob
import json
import os
import re
import sys

from PIL import Image, ImageDraw

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from icone import disegna, SFONDO  # noqa: E402

RADICE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
APP = os.path.join(RADICE, 'android', 'app')
RES = os.path.join(APP, 'src', 'main', 'res')


def leggi(p):
    with open(p, encoding='utf-8') as f:
        return f.read()


def scrivi(p, t):
    with open(p, 'w', encoding='utf-8') as f:
        f.write(t)


def sostituisci(p, vecchio, nuovo):
    t = leggi(p)
    if nuovo in t:
        return
    if vecchio not in t:
        sys.exit(f'ERRORE: non trovo il testo da modificare in {p}:\n{vecchio}')
    scrivi(p, t.replace(vecchio, nuovo, 1))


# 1. permesso di vibrazione
manifest = os.path.join(APP, 'src', 'main', 'AndroidManifest.xml')
sostituisci(manifest, '<uses-permission android:name="android.permission.INTERNET" />',
            '<uses-permission android:name="android.permission.INTERNET" />\n'
            '    <uses-permission android:name="android.permission.VIBRATE" />')

# 2. schermo sempre acceso, solo verticale, tasti del volume per contare
cfg = json.loads(leggi(os.path.join(RADICE, 'capacitor.config.json')))
pkg = cfg['appId']
main = glob.glob(os.path.join(APP, 'src', 'main', 'java', '**', 'MainActivity.java'), recursive=True)
if not main:
    sys.exit('ERRORE: MainActivity.java non trovato')
cartella_java = os.path.dirname(main[0])
scrivi(os.path.join(cartella_java, 'VolumeTasti.java'), f'''package {pkg};

import com.getcapacitor.Plugin;
import com.getcapacitor.PluginCall;
import com.getcapacitor.PluginMethod;
import com.getcapacitor.annotation.CapacitorPlugin;

/** L'app web dice quando i tasti del volume devono contare (solo nella schermata di conteggio). */
@CapacitorPlugin(name = "VolumeTasti")
public class VolumeTasti extends Plugin {{
    static volatile boolean attivo = false;

    @PluginMethod
    public void imposta(PluginCall call) {{
        Boolean v = call.getBoolean("attivo", false);
        attivo = v != null && v;
        call.resolve();
    }}
}}
''')
scrivi(main[0], f'''package {pkg};

import android.os.Bundle;
import android.view.KeyEvent;
import android.view.WindowManager;
import android.webkit.WebView;
import com.getcapacitor.BridgeActivity;

public class MainActivity extends BridgeActivity {{
    private boolean suLungo = false;
    private boolean giuLungo = false;

    @Override
    public void onCreate(Bundle savedInstanceState) {{
        registerPlugin(VolumeTasti.class);
        super.onCreate(savedInstanceState);
        // Schermo sempre acceso mentre l'app e' aperta (conteggio durante lo sbarco).
        getWindow().addFlags(WindowManager.LayoutParams.FLAG_KEEP_SCREEN_ON);
    }}

    /* Tasti del volume durante il conteggio:
       giu = UOMO, su = MINORE, su tenuto 1 s = DONNA, giu tenuto 1 s = ANNULLA (decide l'app web). */
    @Override
    public boolean dispatchKeyEvent(KeyEvent e) {{
        int k = e.getKeyCode();
        boolean su = k == KeyEvent.KEYCODE_VOLUME_UP;
        boolean giu = k == KeyEvent.KEYCODE_VOLUME_DOWN;
        if ((su || giu) && VolumeTasti.attivo) {{
            String nome = su ? "su" : "giu";
            long durata = e.getEventTime() - e.getDownTime();
            if (e.getAction() == KeyEvent.ACTION_DOWN) {{
                if (e.getRepeatCount() == 0) {{
                    if (su) suLungo = false; else giuLungo = false;
                }} else if (durata >= 1000 && !(su ? suLungo : giuLungo)) {{
                    if (su) suLungo = true; else giuLungo = true;
                    invia(nome + "-lungo");
                }}
            }} else if (e.getAction() == KeyEvent.ACTION_UP) {{
                if (!(su ? suLungo : giuLungo)) invia(durata >= 1000 ? nome + "-lungo" : nome);
                if (su) suLungo = false; else giuLungo = false;
            }}
            return true;
        }}
        return super.dispatchKeyEvent(e);
    }}

    private void invia(final String tasto) {{
        if (bridge == null) return;
        final WebView w = bridge.getWebView();
        if (w == null) return;
        w.post(new Runnable() {{
            @Override
            public void run() {{
                w.evaluateJavascript("window.tastoFisico&&window.tastoFisico('" + tasto + "')", null);
            }}
        }});
    }}
}}
''')

# 2b. solo verticale
t = leggi(manifest)
if 'android:screenOrientation' not in t:
    if '<activity' not in t:
        sys.exit('ERRORE: <activity> non trovato nel manifest')
    t = t.replace('<activity', '<activity\n            android:screenOrientation="portrait"', 1)
    scrivi(manifest, t)

# 3. chiave di firma e versione
# La chiave NON sta nel repository: arriva dal segreto CHIAVE_FIRMA (Settings -> Secrets and variables -> Actions).
# Senza segreto si usa una chiave temporanea: l'app funziona, ma per aggiornarla bisogna prima disinstallarla.
chiave = os.path.join(APP, 'contapersone.keystore')
segreto = os.environ.get('CHIAVE_FIRMA', '').strip()
if segreto:
    with open(chiave, 'wb') as f:
        f.write(base64.b64decode(segreto))
    print('Firma: chiave fissa dal segreto CHIAVE_FIRMA')
else:
    import subprocess
    subprocess.run(['keytool', '-genkeypair', '-keystore', chiave, '-storetype', 'PKCS12', '-alias', 'contapersone',
                    '-keyalg', 'RSA', '-keysize', '2048', '-validity', '10000', '-storepass', 'contapersone',
                    '-keypass', 'contapersone', '-dname', 'CN=Contapersone Sbarchi, C=IT'], check=True)
    print('::warning::Segreto CHIAVE_FIRMA assente: APK firmato con una chiave temporanea. '
          'Per installare gli aggiornamenti sopra la versione precedente aggiungi il segreto CHIAVE_FIRMA.')
gradle = os.path.join(APP, 'build.gradle')
versione = json.loads(leggi(os.path.join(RADICE, 'package.json')))['version']
codice = int(os.environ.get('GITHUB_RUN_NUMBER', '1'))
t = leggi(gradle)
t = re.sub(r'versionCode \d+', f'versionCode {codice}', t, count=1)
t = re.sub(r'versionName "[^"]*"', f'versionName "{versione}"', t, count=1)
if 'signingConfigs' not in t:
    if '    buildTypes {' not in t:
        sys.exit('ERRORE: buildTypes non trovato in build.gradle')
    t = t.replace('    buildTypes {', '''    signingConfigs {
        contapersone {
            storeFile file('contapersone.keystore')
            storePassword 'contapersone'
            keyAlias 'contapersone'
            keyPassword 'contapersone'
        }
    }
    buildTypes {
        debug {
            signingConfig signingConfigs.contapersone
        }''', 1)
    t = re.sub(r'(release \{\n)', r'\1            signingConfig signingConfigs.contapersone\n', t, count=1)
scrivi(gradle, t)

# 4. icone
sfondo_col = os.path.join(RES, 'values', 'ic_launcher_background.xml')
if os.path.exists(sfondo_col):
    scrivi(sfondo_col, re.sub(r'#[0-9A-Fa-f]{6,8}', '#0B0F14', leggi(sfondo_col)))
vecchio_fg = os.path.join(RES, 'drawable-v24', 'ic_launcher_foreground.xml')
if os.path.exists(vecchio_fg):
    os.remove(vecchio_fg)
pieno = SFONDO + (255,)
for nome, lato in {'mdpi': 48, 'hdpi': 72, 'xhdpi': 96, 'xxhdpi': 144, 'xxxhdpi': 192}.items():
    d = os.path.join(RES, f'mipmap-{nome}')
    os.makedirs(d, exist_ok=True)
    disegna(lato, 0.74, pieno).convert('RGB').save(os.path.join(d, 'ic_launcher.png'))
    r = disegna(lato * 4, 0.62, pieno)
    maschera = Image.new('L', r.size, 0)
    ImageDraw.Draw(maschera).ellipse([0, 0, r.size[0] - 1, r.size[1] - 1], fill=255)
    tondo = Image.new('RGBA', r.size, (0, 0, 0, 0))
    tondo.paste(r, (0, 0), maschera)
    tondo.resize((lato, lato), Image.LANCZOS).save(os.path.join(d, 'ic_launcher_round.png'))
    fg = int(lato * 108 / 48)
    disegna(fg, 0.56, (0, 0, 0, 0)).save(os.path.join(d, 'ic_launcher_foreground.png'))

# 5. schermata di avvio
for p in glob.glob(os.path.join(RES, 'drawable*', 'splash.png')):
    W, H = Image.open(p).size
    im = Image.new('RGB', (W, H), SFONDO)
    s = int(min(W, H) * 0.35)
    ic = disegna(s, 0.9, (0, 0, 0, 0))
    im.paste(ic, ((W - s) // 2, (H - s) // 2), ic)
    im.save(p)

print(f'Android pronto: versione {versione} (codice {codice}), icone e vibrazione')
