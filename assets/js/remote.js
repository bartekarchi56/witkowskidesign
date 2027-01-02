/*
 * Connection to the Supabase database (supabase/schema.sql).
 * Every call is a database function that checks who is asking, so the
 * anon key in config.js is safe to publish.
 * When CONFIG.supabase is empty, Remote.enabled is false and the pages run
 * the browser-only demo instead.
 */
(function () {
  const cfg = (window.CONFIG && CONFIG.supabase) || {};
  // The Coffee's example card stays a browser demo even when the database is
  // connected, so the QR codes on the printed brochures keep working.
  // Any page can also be opened as a demo with ?demo.
  const q = new URLSearchParams(location.search);
  const demo = q.has('demo') || (CONFIG.demoCards || []).includes((q.get('card') || '').toLowerCase());
  const enabled = Boolean(cfg.url && cfg.anonKey && window.supabase) && !demo;
  // Timbro's tables and functions live in their own schema (see supabase/schema.sql).
  const sb = enabled ? supabase.createClient(cfg.url, cfg.anonKey, { db: { schema: 'timbro' } }) : null;
  const DEVICE = 'timbro:device';
  const ROOT = new URL('../../', document.currentScript.src);
  // Links in emails always open the website (inside the iPhone app the pages are not on the web).
  const WEB = /^https?:$/.test(location.protocol) ? ROOT : new URL(CONFIG.siteUrl);

  // After a stamp, ask the wallet server (CONFIG.walletApi) to update the customer's
  // pass in Apple Wallet. Fire and forget: the stamp itself is already saved.
  function wakeWallet(code) {
    if (!CONFIG.walletApi) return;
    const token = (JSON.parse(localStorage.getItem(DEVICE) || '{}')).token;
    fetch(CONFIG.walletApi.replace(/\/$/, '') + '/notify', { method: 'POST', headers: { 'content-type': 'text/plain' }, body: JSON.stringify({ token, code }) }).catch(() => {});
  }

  async function rpc(fn, args = {}) {
    const { data, error } = await sb.rpc(fn, args);
    if (error) {
      // The café hasn't chosen a plan yet (supabase/updates/31): a clear message instead of the database's.
      if (/PLAN_REQUIRED/.test(error.message || '')) throw new Error(({
        it: 'Questa carta non è ancora attiva: il locale deve prima scegliere un piano.',
        en: 'This card isn\'t active yet: the café needs to choose a plan first.',
        pl: 'Ta karta nie jest jeszcze aktywna: lokal musi najpierw wybrać plan.'
      })[(window.I18N && I18N.lang) || 'en'] || 'This card isn\'t active yet.');
      if (/CARD_LIMIT/.test(error.message || '')) throw new Error(({
        it: 'Il piano Start ha un modello di carta. Passa a Pro per gestirne di più.',
        en: 'The Start plan has one card design. Switch to Pro to run more.',
        pl: 'Plan Start ma jeden wzór karty. Przejdź na Pro, aby mieć ich więcej.'
      })[(window.I18N && I18N.lang) || 'en']);
      const say = o => o[(window.I18N && I18N.lang) || 'en'] || o.en;
      if (/expired or was already used/.test(error.message || '')) throw new Error(say({
        it: 'Questo codice è scaduto o è già stato usato. Chiedine uno nuovo al titolare.',
        en: 'This code has expired or was already used. Ask the owner for a new one.',
        pl: 'Ten kod wygasł albo został już użyty. Poproś właściciela o nowy.',
        es: 'Este código ha caducado o ya se ha usado. Pide uno nuevo al dueño.',
        ru: 'Код истёк или уже использован. Попросите у владельца новый.'
      }));
      if (/phone is not linked/.test(error.message || '')) throw Object.assign(new Error(say({
        it: 'Questo telefono non è più collegato. Chiedi al titolare un nuovo codice.',
        en: 'This phone is not linked any more. Ask the owner for a new code.',
        pl: 'Ten telefon nie jest już połączony. Poproś właściciela o nowy kod.',
        es: 'Este teléfono ya no está vinculado. Pide al dueño un código nuevo.',
        ru: 'Этот телефон больше не подключён. Попросите у владельца новый код.'
      })), { unlinked: true });
      throw new Error(error.message || 'Something went wrong. Try again.');
    }
    return data;
  }
  // Calls a Supabase Edge Function (supabase/functions/), as the logged-in user.
  async function edge(name, body = {}) {
    const { data, error } = await sb.functions.invoke(name, { body });
    if (error) {
      let msg = error.message;
      try { msg = (await error.context.json()).error || msg; } catch (e) { /* not JSON */ }
      throw new Error(msg);
    }
    return data;
  }
  const device = () => { try { return JSON.parse(localStorage.getItem(DEVICE)); } catch (e) { return null; } };

  window.Remote = {
    enabled,
    demo,

    // ---- customers ----
    getCard: id => rpc('get_card', { p_card_id: id }),
    // who = { name, email, phone, birthDate: 'YYYY-MM-DD', marketing, ref (the code of the friend who invited them) }
    joinCard: (id, who) => rpc('join_card', { p_card_id: id, p_name: who.name, p_email: who.email, p_phone: who.phone, p_birth: who.birthDate, p_marketing: !!who.marketing, p_ref: who.ref || null, ...(who.look === 1 ? { p_look: 1 } : {}) }),
    getMyCard: (code, secret) => rpc('get_my_card', { p_code: code, p_secret: secret }),

    // ---- the cashier's phone ----
    device,
    async linkDevice(code, name) {
      const old = device();   // linked before: the same phone, not one more
      const r = await rpc('device_link', { p_code: code, p_name: name, ...(old && old.token ? { p_old: old.token } : {}) });
      localStorage.setItem(DEVICE, JSON.stringify({ token: r.token, id: r.id, business: r.business, name }));
      return r;
    },
    forgetDevice() { localStorage.removeItem(DEVICE); },   // only on this phone: the owner's list no longer has it
    async unlinkDevice() {
      const d = device(); localStorage.removeItem(DEVICE);
      if (d && d.token) try { await rpc('device_unlink', { p_token: d.token }); } catch (e) { /* offline: the owner can remove it from the list */ }
    },
    lookup: code => rpc('stamper_lookup', { p_token: device().token, p_code: code }),
    // A friend's first stamp also gives whoever invited them one (r.extra.friend): their Wallet card wakes too.
    stamp: (code, delta) => rpc('stamper_stamp', { p_token: device().token, p_code: code, p_delta: delta }).then(r => (wakeWallet(code), r.extra && r.extra.friend && wakeWallet(r.extra.friend), r)),
    gift: code => rpc('stamper_gift', { p_token: device().token, p_code: code }).then(r => (wakeWallet(code), r)),
    redeem: code => rpc('stamper_redeem', { p_token: device().token, p_code: code }).then(r => (wakeWallet(code), r)),

    // ---- owner login ----
    async session() { return (await sb.auth.getSession()).data.session; },
    async signIn(email, password) { const { data, error } = await sb.auth.signInWithPassword({ email, password }); if (error) throw error; return data; },
    // details: name, business, type, city, address, phone, instagram (saved with the account).
    // redirect: where the confirmation email's link lands, from the site root (default: the dashboard).
    async signUp(email, password, details = {}, redirect = 'app/dashboard.html') {
      const { data, error } = await sb.auth.signUp({ email, password, options: { data: details, emailRedirectTo: new URL(redirect, WEB).href } });
      if (error) throw error; return data;
    },
    async resetPassword(email) { const { error } = await sb.auth.resetPasswordForEmail(email, { redirectTo: new URL('app/login.html?reset=1', WEB).href }); if (error) throw error; },
    async updatePassword(password) { const { error } = await sb.auth.updateUser({ password }); if (error) throw error; },
    // Never waits long: without a connection (or a slow one) this phone is still logged out.
    async signOut() {
      await Promise.race([sb.auth.signOut().catch(() => {}), new Promise(r => setTimeout(r, 2500))]);
      try { Object.keys(localStorage).filter(k => /^sb-.+-auth-token/.test(k)).forEach(k => localStorage.removeItem(k)); } catch (e) {}
    },
    // Sends people who are not logged in to the login page.
    async requireLogin() {
      const s = await this.session();
      if (!s) {
        const here = location.href.slice(ROOT.href.length);   // e.g. 'app/dashboard.html?card=…' or 'studio/'
        location.href = new URL('app/login.html?next=' + encodeURIComponent(here), ROOT).href;
        return null;
      }
      return s;
    },

    // ---- owner dashboard ----
    ownerData: () => rpc('owner_data'),
    // Deletes the owner's business, cards, customers and login. { error: 'subscription' } while a plan still renews.
    deleteAccount: () => rpc('owner_delete_account'),
    // Subscriptions (Stripe): each returns { url } to open.
    checkout: (plan, interval, locations = 1) => edge('stripe-checkout', { plan, interval, locations, currency: CONFIG.currency().toLowerCase() }),
    billingPortal: () => edge('stripe-portal'),
    saveCard: card => rpc('owner_save_card', { p_card: card }),
    // A card with two colour versions: make the other one the main design (update 37a).
    chooseLook: cardId => rpc('owner_choose_look', { p_card_id: cardId }),
    saveMessages: (cardId, messages) => rpc('owner_save_messages', { p_card_id: cardId, p_messages: messages }),
    // A message to all customers: saved in the database, then the wallet server wakes their
    // Wallet cards (as the owner, so only the card's own café can). Returns the card.
    async sendNews(cardId, text) {
      const card = await rpc('owner_send_news', { p_card_id: cardId, p_text: text });
      const s = await this.session();
      if (CONFIG.walletApi && s) {
        await fetch(CONFIG.walletApi.replace(/\/$/, '') + '/news', { method: 'POST', headers: { 'content-type': 'application/json', authorization: `Bearer ${s.access_token}` }, body: JSON.stringify({ card: cardId }) }).catch(() => {});
      }
      return card;
    },
    sendDesign: (cardId, kind, design, note, images, links) => rpc('owner_send_design', { p_card_id: cardId, p_kind: kind, p_design: design, p_note: note, p_images: images, p_links: links }),
    linkCode: () => rpc('owner_link_code'),
    removeDevice: id => rpc('owner_remove_device', { p_device_id: id }),
    setDeviceLocation: (id, location) => rpc('owner_set_device_location', { p_device_id: id, p_location: location }),
    // Online orders from Wolt, Uber Eats, Glovo, Deliveroo reports (assets/js/online.js).
    onlineOrders: cardId => rpc('owner_online_orders', { p_card_id: cardId }),
    importOrders: (cardId, orders) => rpc('owner_import_orders', { p_card_id: cardId, p_orders: orders }),
    clearOrders: (cardId, platform) => rpc('owner_clear_orders', { p_card_id: cardId, p_platform: platform }),

    // ---- gift cards (supabase/updates/32a-b, functions gift-connect and gift-checkout) ----
    gifts: () => rpc('owner_gifts'),
    saveGift: gift => rpc('owner_gift_save', { p_gift: gift }),
    giftConnect: () => edge('gift-connect'),
    giftShop: business => rpc('gift_shop', { p_business: business }),
    giftBuy: body => edge('gift-checkout', body),
    giftGet: code => rpc('gift_get', { p_code: code }),
    giftBySession: session => rpc('gift_by_session', { p_session: session }),
    voucher: code => { const d = device(); return rpc('stamper_voucher', { p_token: d && d.token, p_code: code }); },
    voucherSpend: (code, cents) => { const d = device(); return rpc('stamper_voucher_spend', { p_token: d && d.token, p_code: code, p_amount: cents }); },

    // ---- Witkowski Design ----
    adminCards: () => rpc('admin_cards'),
    publish: (cardId, design) => rpc('admin_publish', { p_card_id: cardId, p_design: design }),
    askChanges: (cardId, reply) => rpc('admin_ask_changes', { p_card_id: cardId, p_reply: reply }),
    setPlan: (cardId, plan) => rpc('admin_set_plan', { p_card_id: cardId, p_plan: plan }),
    deleteCards: ids => rpc('admin_delete_cards', { p_ids: ids }),
    stripeSetup: plans => edge('stripe-setup', { plans }),
    // Google Maps search for the questionnaire (start/, function places): public, no login.
    places: body => edge('places', body),
    // Leads (studio/leads.html): find places, list, skip, preview and send the first e-mail.
    leads: body => edge('leads', body)
  };
})();
