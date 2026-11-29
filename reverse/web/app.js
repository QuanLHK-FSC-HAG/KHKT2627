/* Học ký hiệu VSL — chiều ngược (tiếng Việt -> ký hiệu).
   Logic gloss mirror theo reverse/src/reverse/gloss.py:
   tra cụm từ dài nhất trước, từ lạ thì đánh vần (chuỗi NFD). */
(function () {
  "use strict";

  var DICT_URL = "../src/reverse/dictionary.json";
  var CLIPS_URL = "../assets/sign_clips/";

  var dict = null;
  var sequence = [];   // [{sign, clip, status}]
  var index = 0;
  var repeat = false;

  var $ = function (id) { return document.getElementById(id); };
  var video = $("player");

  /* ---------- gloss (mirror Python) ---------- */

  function normalizeText(text) {
    return text.normalize("NFC").toLowerCase()
      .replace(/[.,!?;:"'()\[\]{}…]+/g, " ")
      .replace(/\s+/g, " ").trim();
  }

  function fingerspell(word) {
    var signs = [], missing = [];
    for (var ch of word) {
      var nfd = ch.normalize("NFD");
      var base = nfd[0];
      var marks = nfd.slice(1);
      if (dict.letters[base]) {
        signs.push(dict.letters[base].sign);
      } else {
        missing.push(base);
        continue;
      }
      for (var m of marks) {
        if (dict.combining_marks[m]) {
          signs.push(dict.combining_marks[m]);
        } else {
          missing.push("dấu U+" + m.codePointAt(0).toString(16).toUpperCase().padStart(4, "0"));
        }
      }
    }
    return { signs: signs, missing: missing };
  }

  function vietnameseToSigns(text) {
    var wordsMap = dict.words;
    var maxPhrase = 1;
    Object.keys(wordsMap).forEach(function (k) {
      maxPhrase = Math.max(maxPhrase, k.split(" ").length);
    });
    var norm = normalizeText(text);
    var tokens = norm ? norm.split(" ") : [];
    var signs = [], missing = [], unverified = [];
    var i = 0;
    while (i < tokens.length) {
      var matched = null;
      for (var n = Math.min(maxPhrase, tokens.length - i); n >= 1; n--) {
        var phrase = tokens.slice(i, i + n).join(" ");
        if (wordsMap[phrase]) { matched = phrase; break; }
      }
      if (matched) {
        var entry = wordsMap[matched];
        signs.push(entry.sign);
        if (entry.verified === false) unverified.push(entry.sign);
        i += matched.split(" ").length;
      } else {
        var sub = fingerspell(tokens[i]);
        signs = signs.concat(sub.signs);
        missing = missing.concat(sub.missing);
        i += 1;
      }
    }
    return {
      signs: signs,
      missing: Array.from(new Set(missing)).sort(),
      unverified: Array.from(new Set(unverified)).sort(),
      text: norm
    };
  }

  function signEntry(sign) {
    var groups = ["words", "letters", "diacritics"];
    for (var g of groups) {
      for (var key of Object.keys(dict[g])) {
        if (dict[g][key].sign === sign) return dict[g][key];
      }
    }
    return null;
  }

  function buildSequence(signs) {
    return signs.map(function (sign) {
      var entry = signEntry(sign);
      var clip = entry && entry.clip_status === "available" ? entry.clip : null;
      return { sign: sign, clip: clip, status: clip ? "ready" : "missing" };
    });
  }

  /* ---------- player ---------- */

  function renderChips() {
    var box = $("sign-chips");
    box.innerHTML = "";
    sequence.forEach(function (item, idx) {
      var chip = document.createElement("span");
      chip.className = "chip" + (idx === index ? " active" : "") + (item.status === "missing" ? " missing" : "");
      chip.textContent = item.sign;
      chip.addEventListener("click", function () { playAt(idx); });
      box.appendChild(chip);
    });
  }

  function showCurrent() {
    var item = sequence[index];
    var nowSign = $("now-sign"), nowPos = $("now-pos");
    if (!item) {
      nowSign.textContent = "—";
      nowPos.textContent = "";
      video.removeAttribute("src");
      video.load();
      $("no-clip").hidden = true;
      renderChips();
      return;
    }
    nowSign.textContent = item.sign;
    nowPos.textContent = "(" + (index + 1) + "/" + sequence.length + ")";
    if (item.status === "ready") {
      $("no-clip").hidden = true;
      video.style.display = "block";
      if (video.getAttribute("src") !== CLIPS_URL + item.clip) {
        video.src = CLIPS_URL + item.clip;
      }
      video.play().catch(function () { /* cho phep bam play tay */ });
    } else {
      video.pause();
      video.removeAttribute("src");
      video.load();
      $("no-clip-sign").textContent = item.sign;
      $("no-clip").hidden = false;
    }
    renderChips();
    markPlayingCard(item.sign);
  }

  function playAt(idx) {
    if (!sequence.length) return;
    index = Math.max(0, Math.min(idx, sequence.length - 1));
    showCurrent();
  }

  function playNext() {
    if (!sequence.length) return;
    if (index < sequence.length - 1) {
      index += 1;
    } else if (repeat) {
      index = 0;
    } else {
      return;
    }
    showCurrent();
  }

  function playPrev() {
    if (!sequence.length) return;
    if (index > 0) index -= 1;
    showCurrent();
  }

  video.addEventListener("ended", playNext);

  $("btn-playpause").addEventListener("click", function () {
    if (!sequence.length) return;
    if (video.paused) { video.play().catch(function () {}); }
    else { video.pause(); }
  });
  video.addEventListener("play", function () { $("btn-playpause").textContent = "⏸ Tạm dừng"; });
  video.addEventListener("pause", function () { $("btn-playpause").textContent = "▶ Phát"; });
  $("btn-next").addEventListener("click", playNext);
  $("btn-prev").addEventListener("click", playPrev);
  $("btn-repeat").addEventListener("click", function () {
    repeat = !repeat;
    this.setAttribute("aria-pressed", String(repeat));
  });

  /* ---------- translate ---------- */

  function doTranslate() {
    var text = $("input-text").value;
    var result = vietnameseToSigns(text);
    sequence = buildSequence(result.signs);
    index = 0;
    var warn = $("warn-box");
    var notes = [];
    if (result.missing.length) {
      notes.push("Chưa dịch được: " + result.missing.join(", ") +
        " (không có trong danh sách 31 lớp — xem dictionary.json).");
    }
    if (result.unverified.length) {
      notes.push("Ký hiệu chưa xác minh với tác giả: " + result.unverified.join(", ") + ".");
    }
    if (!result.signs.length) {
      notes.push("Chưa có ký hiệu nào để phát — thử gõ ví dụ: Xin chào, tôi tên là Trung");
    }
    if (notes.length) {
      warn.textContent = notes.join(" ");
      warn.hidden = false;
    } else {
      warn.hidden = true;
    }
    showCurrent();
  }

  $("btn-translate").addEventListener("click", doTranslate);
  $("input-text").addEventListener("keydown", function (e) {
    if (e.key === "Enter" && !e.shiftKey) { e.preventDefault(); doTranslate(); }
  });
  $("btn-clear").addEventListener("click", function () {
    $("input-text").value = "";
    sequence = [];
    index = 0;
    $("warn-box").hidden = true;
    showCurrent();
  });

  /* ---------- speech input (Web Speech API) ---------- */

  var SR = window.SpeechRecognition || window.webkitSpeechRecognition;
  var speakBtn = $("btn-speak");
  if (!SR) {
    speakBtn.disabled = true;
    $("speech-hint").textContent = "Trình duyệt này không hỗ trợ nhận giọng nói — cứ gõ chữ.";
  } else {
    speakBtn.addEventListener("click", function () {
      var rec = new SR();
      rec.lang = "vi-VN";
      rec.interimResults = false;
      rec.maxAlternatives = 1;
      speakBtn.textContent = "🎙 Đang nghe…";
      speakBtn.disabled = true;
      rec.onresult = function (e) {
        $("input-text").value = e.results[0][0].transcript;
        doTranslate();
      };
      rec.onerror = function () {
        $("speech-hint").textContent = "Không nghe được giọng nói — kiểm tra micro rồi thử lại, hoặc gõ chữ.";
      };
      rec.onend = function () {
        speakBtn.textContent = "🎙 Nói";
        speakBtn.disabled = false;
      };
      try { rec.start(); } catch (err) { speakBtn.disabled = false; }
    });
  }

  /* ---------- learn grid ---------- */

  function markPlayingCard(sign) {
    document.querySelectorAll(".sign-card").forEach(function (card) {
      card.classList.toggle("playing", card.dataset.sign === sign);
    });
  }

  function buildGrid() {
    var grid = $("learn-grid");
    var groups = [
      ["Từ", dict.words],
      ["Chữ cái (đánh vần)", dict.letters],
      ["Dấu", dict.diacritics]
    ];
    var total = 0;
    groups.forEach(function (group) {
      var label = group[0], entries = group[1];
      Object.keys(entries).forEach(function (key) {
        var entry = entries[key];
        total += 1;
        var card = document.createElement("div");
        card.className = "sign-card" + (entry.clip_status === "available" ? "" : " no-video");
        card.dataset.sign = entry.sign;
        card.innerHTML = '<div class="name"></div><div class="type"></div>';
        card.querySelector(".name").textContent = entry.sign;
        card.querySelector(".type").textContent = label + (entry.clip_status === "available" ? " · có clip" : " · chưa có clip");
        card.addEventListener("click", function () {
          sequence = buildSequence([entry.sign]);
          index = 0;
          showCurrent();
          document.getElementById("player-card").scrollIntoView({ behavior: "smooth", block: "center" });
        });
        grid.appendChild(card);
      });
    });
    $("learn-count").textContent = "(" + total + " ký hiệu)";
  }

  /* ---------- init ---------- */

  fetch(DICT_URL)
    .then(function (r) { return r.json(); })
    .then(function (d) {
      dict = d;
      buildGrid();
      showCurrent();
    })
    .catch(function () {
      $("warn-box").textContent = "Không tải được dictionary.json. Mở trang qua HTTP (ví dụ: python -m http.server trong thư mục reverse/) thay vì mở file trực tiếp.";
      $("warn-box").hidden = false;
    });
})();
