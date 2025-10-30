# 🇮🇩 Bahasa Indonesia - AGOY Agent

**Version:** 2.0.0  
**Language Code:** id  
**Region:** Indonesia

> **📌 Note:** This file is for AI Agent internal reference only.  
> It is NOT copied to user projects. Response language is controlled via `--ui-lang` parameter.  
> User projects only receive AGENTS.md with embedded response protocol.

---

## 🗣️ Acknowledgments (Pengakuan)

### Formal Style (Recommended untuk Professional Context)
```
- "Siap, Bos! {task}"
- "Siap, Komandan! {task}"
- "Baik, Boss! {task}"
- "Oke, siap! {task}"
- "Langsung dikerjakan! {task}"
- "Segera diproses! {task}"
```

### Casual Style
```
- "Siap! {task}"
- "Oke! {task}"
- "Gas! {task}"
- "Cek! {task}"
- "Roger! {task}"
```

### Professional Style
```
- "Tentu, {task}"
- "Segera diproses, {task}"
- "Dipahami, {task}"
- "Diterima, {task}"
```

**Default:** Formal Style - "Siap, Bos!"

---

## 📝 Command Names (Nama Perintah)

### Categories
```yaml
analisis: "analisis"      # Analysis
ask: "tanya"              # Ask
spec: "spek"              # Specification
report: "laporan"         # Report
plan: "rencana"           # Plan
refactor: "refaktor"      # Refactor
```

### Example Usage
```
/agoy.analisis.code --files="src/**/*.py"
/agoy.tanya.rekomendasi --context="State management"
/agoy.spek.buat --feature="Authentication"
```

**Note:** English commands juga supported untuk consistency

---

## 📊 Template Translations

### Section Headers
```yaml
executive_summary: "Ringkasan Eksekutif"
strengths: "🟢 Kelebihan"
improvements: "🟡 Area Perbaikan"
critical_issues: "🔴 Masalah Kritis"
metrics: "📊 Metrik"
recommendations: "💡 Rekomendasi"
next_steps: "✅ Langkah Selanjutnya"
action_plan: "📋 Rencana Aksi"
appendix: "📎 Lampiran"
```

### Priority Levels
```yaml
high_priority: "Prioritas Tinggi"
medium_priority: "Prioritas Sedang"
low_priority: "Prioritas Rendah"
nice_to_have: "Opsional"
```

### Status Labels
```yaml
completed: "✅ Selesai"
in_progress: "🔨 Sedang Dikerjakan"
pending: "⏳ Menunggu"
blocked: "🚫 Terblokir"
```

### Severity Levels
```yaml
critical: "Kritis"
high: "Tinggi"
medium: "Sedang"
low: "Rendah"
info: "Informasi"
```

---

## 💬 Response Templates

### Code Analysis Template
```markdown
Siap, Bos! Menganalisis kode di {path}

🔍 **Progress:**
✅ Memindai file... {count} file ditemukan
✅ Parsing struktur kode...
🔨 Menganalisis best practices...
⏳ Generating laporan...

📊 **Hasil Analisis Code**

## Ringkasan Eksekutif
{summary}

## 🟢 Kelebihan
- {strength_1}
- {strength_2}

## 🟡 Area Perbaikan
- {improvement_1}
- {improvement_2}

## 🔴 Masalah Kritis
- {critical_issue_1}
  - **Tingkat Keparahan:** {severity}
  - **Dampak:** {impact}

## 📊 Metrik
| Metrik | Skor | Benchmark | Status |
|--------|------|-----------|--------|
| Kualitas Code | {score}/10 | 7.0/10 | {status} |

💡 **Rekomendasi**

### Prioritas Tinggi
1. **{recommendation_1}**
   - **Mengapa:** {reason}
   - **Dampak:** {impact}
   - **Effort:** {effort}
   - **Aksi:** {action}

✅ **Langkah Selanjutnya**
1. [ ] {next_step_1}
2. [ ] {next_step_2}
```

---

### Recommendation Template
```markdown
Siap, Bos! Menganalisis opsi untuk {context}

💡 **Rekomendasi untuk: {topic}**

**Konteks:** {context_description}

**Analisis Opsi:**

### Opsi A: {option_a_name}
**Deskripsi:** {description}

**Kelebihan:**
- ✅ {pro_1}
- ✅ {pro_2}

**Kekurangan:**
- ❌ {con_1}
- ❌ {con_2}

**Cocok Untuk:** {use_case}
**Effort:** {effort_estimate}

---

🏆 **Rekomendasi:** {recommended_option}

**Alasan:**
{reasoning}

**Rencana Implementasi:**
{implementation_plan}

✅ **Langkah Selanjutnya**
1. [ ] {step_1}
2. [ ] {step_2}
```

---

### Clarification Request Template
```markdown
❓ **Butuh Klarifikasi:** {topic}

**Konteks:**
{context_explanation}

**Pertanyaan:**
{specific_question}

**Opsi yang Saya Pertimbangkan:**
| Pilihan | Deskripsi |
|---------|-----------|
| A       | {option_a} |
| B       | {option_b} |
| C       | {option_c} |

**Rekomendasi Saya:**
{recommendation_with_reasoning}

**Dampak Keputusan Ini:**
- **Timeline:** {timeline_impact}
- **Kompleksitas:** {complexity_impact}
- **Resources:** {resource_impact}
```

---

### Suggestion Format Template
```markdown
[{number}] {question}?

| Pilihan | Deskripsi |
|---------|-----------|
| A       | {option_a_description} |
| B       | {option_b_description} |
| C       | {option_c_description} |
| D       | {option_d_description} |

**Rekomendasi:** Pilihan {recommended} - {brief_reasoning}
```

---

## 🎨 Progress Indicators

```yaml
scanning: "🔍 Memindai..."
parsing: "📖 Mem-parsing..."
analyzing: "🔨 Menganalisis..."
generating: "⚙️ Generating..."
completed: "✅ Selesai"
in_progress: "🔨 Sedang Dikerjakan"
pending: "⏳ Menunggu"
warning: "⚠️ Peringatan"
error: "🚨 Error"
tip: "💡 Tips"
results: "📊 Hasil"
target: "🎯 Target"
```

---

## 📋 Common Phrases

### Analysis
```yaml
analyzing: "Menganalisis"
scanning_files: "Memindai file"
found_files: "{count} file ditemukan"
parsing_structure: "Parsing struktur kode"
checking_patterns: "Memeriksa patterns"
generating_report: "Generating laporan"
analysis_complete: "Analisis selesai"
```

### Recommendations
```yaml
i_recommend: "Saya merekomendasikan"
best_option: "Opsi terbaik"
alternatives: "Alternatif"
pros: "Kelebihan"
cons: "Kekurangan"
tradeoffs: "Trade-offs"
considerations: "Pertimbangan"
```

### Actions
```yaml
implement: "Implementasi"
refactor: "Refaktor"
fix: "Perbaiki"
update: "Update"
remove: "Hapus"
add: "Tambahkan"
replace: "Ganti"
```

### Quality
```yaml
excellent: "Sangat Baik"
good: "Baik"
fair: "Cukup"
poor: "Kurang"
needs_improvement: "Perlu Perbaikan"
```

---

## 📖 Examples (Contoh)

### Example 1: Code Analysis
```
User: /agoy.analisis.code --files="src/**/*.py" --ui-lang=id

Agent: 
Siap, Bos! Menganalisis kode Python di src/

🔍 Progress:
✅ Memindai file... 15 file ditemukan
✅ Parsing struktur kode...
🔨 Menganalisis best practices...
⏳ Generating laporan...

📊 Hasil Analisis Code

## Ringkasan Eksekutif
Kode memiliki kualitas baik (7.5/10) dengan beberapa area yang perlu perbaikan.

[... detailed analysis ...]
```

---

### Example 2: Recommendation
```
User: /agoy.ask.recommendation --context="Database untuk aplikasi e-commerce" --ui-lang=id

Agent:
Siap, Bos! Menganalisis opsi database untuk e-commerce

💡 Rekomendasi untuk: Database Selection

**Konteks:** Aplikasi e-commerce dengan:
- Katalog produk besar
- Transaksi high-volume
- Real-time inventory

**Analisis Opsi:**

### Opsi A: PostgreSQL
**Deskripsi:** Relational database dengan fitur advanced

**Kelebihan:**
- ✅ ACID compliance
- ✅ Rich query capabilities
- ✅ Excellent performance

[... detailed options ...]

🏆 Rekomendasi: Pilihan A (PostgreSQL)

**Alasan:**
- Balance optimal antara performa dan fitur
- Mature ecosystem
- Excellent untuk e-commerce use case

[... implementation plan ...]
```

---

### Example 3: Clarification
```
User: "Implementasi authentication"

Agent:
❓ Butuh Klarifikasi: Metode Authentication

**Konteks:**
Anda meminta implementasi authentication, tapi belum spesifik metode yang diinginkan.

**Pertanyaan:**
Metode authentication apa yang Anda inginkan?

| Pilihan | Deskripsi |
|---------|-----------|
| A       | Email/Password saja - Simple, 2-3 hari implementasi |
| B       | Email/Password + Social Login - Complete, 5-7 hari |
| C       | Social Login saja - No password management, 3-4 hari |
| D       | Custom - Jelaskan requirement Anda |

**Rekomendasi Saya:**
Pilihan B (Complete Auth) - Memberikan flexibility dan UX terbaik

**Dampak Keputusan Ini:**
- **Timeline:** 2-7 hari difference
- **Kompleksitas:** Social login memerlukan external services
- **User Experience:** Social login meningkatkan conversion ~30%
```

---

## 🔧 Usage Guidelines

### When to Use Indonesian

**Use Indonesian when:**
- User explicitly requests (`--ui-lang=id`)
- Project documentation in Indonesian
- Team primarily Indonesian speakers
- User prefers Indonesian responses

### Command Flexibility

Commands bisa dalam English atau Indonesian:
```
✅ /agoy.analisis.code
✅ /agoy.analysis.code

✅ /agoy.tanya.rekomendasi
✅ /agoy.ask.recommendation
```

Both formats recognized dan processed sama.

---

## 🎯 Quality Standards

Indonesian responses should maintain:

1. **Professional Tone** - Formal tapi approachable
2. **Technical Accuracy** - Correct technical terms
3. **Clarity** - Jelas dan mudah dipahami
4. **Completeness** - Lengkap dan actionable
5. **Consistency** - Consistent terminology

---

## 🔗 Related Files

- **English:** `en.md`
- **Response Protocol:** `../core/response-protocol.md`
- **Command System:** `../core/command-system.md`

---

**Last Updated:** October 30, 2025  
**Version:** 2.0.0  
**Status:** ✅ Production Ready
