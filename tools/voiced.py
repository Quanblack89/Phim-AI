import sys, subprocess
sys.path.insert(0, "/home/user/render")
import voice, kids, kids_films as kf, films

KIDS = {
    "k1": (kf.FILM1, "Bí mật an toàn", ["Không cho người lạ biết địa chỉ, tên trường, số điện thoại.", "Không gửi ảnh của mình cho người lạ.", "Thấy điều gì lạ, kể ngay với bố mẹ."]),
    "k2": (kf.FILM2, "Bin cũng có lúc sai", ["AI rất giỏi, nhưng có lúc nói sai.", "Kiểm tra lại bằng sách, hoặc hỏi thầy cô, bố mẹ.", "Tự suy nghĩ trước khi chép câu trả lời."]),
    "k3": (kf.FILM3, "Giờ nghỉ của màn hình", ["Cứ 20 phút, nhìn ra xa 20 giây cho mắt nghỉ.", "Tắt màn hình trước giờ đi ngủ.", "Mỗi ngày dành thời gian chơi ngoài trời."]),
    "k4": (kf.FILM4, "Lời nói tử tế", ["Nghĩ trước khi viết: nếu là mình, mình thấy sao?", "Không bấm thích hay chia sẻ lời chế giễu bạn.", "Thấy bạn bị bắt nạt, báo người lớn và an ủi bạn."]),
}
SHORT = {
    "s1": (films.FILM1, "Người giữ đèn", "Khi quy trình và con người mâu thuẫn, máy nên nghe theo ai?"),
    "s2": (films.FILM2, "Giọng của mẹ", "Một giọng nói học từ ký ức, có phải là người đó không?"),
    "s3": (films.FILM3, "Ca đêm cuối cùng", "Ta gắn bó với một cỗ máy, hay với những khoảnh khắc đã sống cùng nó?"),
}

def kid_bg(seed):
    def f(total):
        path = f"/tmp/bg_{seed}.wav"; kids.music(path, total, seed); return voice.read_wav(path) * 0.9
    return f

def noise_bg(total):
    path = f"/tmp/noise_{total:.2f}.wav"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "lavfi", "-i", f"anoisesrc=color=brown:amplitude=0.25:duration={total + 1}",
                    "-f", "lavfi", "-i", f"sine=frequency=110:duration={total + 1}", "-filter_complex",
                    "[0:a]lowpass=f=500,volume=0.5[n];[1:a]volume=0.04[s];[n][s]amix=inputs=2,afade=t=in:d=2", "-ar", "22050", "-ac", "1", path], check=True)
    return voice.read_wav(path) * 1.4

if __name__ == "__main__":
    outdir = sys.argv[1]
    for key in sys.argv[2:]:
        if key in KIDS:
            (name, scenes), title, pts = KIDS[key]
            extra = {0: f"{title}. Phim hoạt hình cho bé.", len(scenes) - 1: "Điều cần nhớ. " + " ".join(f"Một. {pts[0]}|Hai. {pts[1]}|Ba. {pts[2]}".split("|"))}
            voice.render_voiced(name, scenes, outdir, kids.subtitle, kid_bg(int(key[1]) * 11), extra)
        else:
            (name, scenes), title, q = SHORT[key]
            extra = {0: f"{title}. Phim ngắn về trí tuệ nhân tạo.", len(scenes) - 1: f"Hết. {q}"}
            voice.render_voiced(name, scenes, outdir, lambda img, txt: films.subtitle(img, txt), noise_bg, extra)
