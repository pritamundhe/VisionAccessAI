const express = require('express');
const admin = require('firebase-admin');
const bodyParser = require('body-parser');
const cors = require('cors');

const serviceAccount = require('./serviceAccountKey.json');

admin.initializeApp({
  credential: admin.credential.cert(serviceAccount)
});

const app = express();
app.use(cors());
app.use(bodyParser.json());

/*
 Simple in-memory store of tokens by name.
 Production: use a database.
*/
const devices = {}; // name -> token

app.post('/register', (req, res) => {
  const { token, name } = req.body;
  if (!token) return res.status(400).json({ ok: false, error: 'missing token' });
  const n = name || `device-${Date.now()}`;
  devices[n] = token;
  console.log('Registered', n);
  return res.json({ ok: true, name: n });
});

app.get('/devices', (req, res) => {
  return res.json({ ok: true, devices });
});

app.post('/send', async (req, res) => {
  try {
    const { targetToken, targetName, pattern, from } = req.body;
    if (!pattern) return res.status(400).json({ ok: false, error: 'missing pattern' });

    let token = targetToken;
    if (!token && targetName) token = devices[targetName];
    if (!token) return res.status(400).json({ ok: false, error: 'no target token provided' });

    const message = {
      token: token,
      android: {
        priority: 'high',
        notification: {
          title: `Pattern from ${from || 'someone'}`,
          body: pattern
        }
      },
      data: {
        pattern: pattern,
        from: from || 'someone'
      }
    };

    const resp = await admin.messaging().send(message);
    console.log('Sent message:', resp);
    return res.json({ ok: true, resp });
  } catch (err) {
    console.error(err);
    return res.status(500).json({ ok: false, error: err.message });
  }
});

const port = 3000;
app.listen(port, () => console.log('vibe-server running on', port));
