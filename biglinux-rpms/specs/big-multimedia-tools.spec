# Template for the BigLinux multimedia tools, merged into one RPM:
#   biglinux/big-video-converter  (GTK4 python video converter; verified deps:
#       python python-gobject gtk4 ffmpeg python-cairo python-mpv libadwaita
#       libva-utils python-opengl vte4)
#   biglinux/big-audio-converter  (GTK4 python audio converter; python
#       python-gobject gtk4 ffmpeg python-cairo libadwaita python-mpv)
#   biglinux/bigocrpdf            (GTK4 OCR; heavy python-ml deps: rapidocr,
#       openvino, opencv... — shipped with those deps best-effort, see below)
#   biglinux/bigcam               (webcam tool)
Name:           big-multimedia-tools
Version:        0.0.0
Release:        1%{?dist}
Summary:        BigLinux multimedia tools (converters, OCR, camera)

License:        MIT AND GPL-3.0-or-later
URL:            https://github.com/biglinux
Source0:        %{url}/big-video-converter/archive/refs/heads/main.tar.gz#/video-converter.tar.gz
Source1:        %{url}/big-audio-converter/archive/refs/heads/main.tar.gz#/audio-converter.tar.gz
Source2:        %{url}/bigocrpdf/archive/refs/heads/main.tar.gz#/ocrpdf.tar.gz
Source3:        %{url}/bigcam/archive/refs/heads/main.tar.gz#/bigcam.tar.gz
BuildArch:      noarch

# Verified against the installed packages:
Requires:       python3
Requires:       python3-gobject
Requires:       python3-cairo
Requires:       gtk4
Requires:       libadwaita
Requires:       ffmpeg
Requires:       libva-utils
Requires:       vte291
Recommends:     python3-mpv
Recommends:     python3-opengl
# bigocrpdf's ML stack (rapidocr/openvino/opencv/pikepdf) is Fedora-packaged
# partially; kept as weak deps so the converters never fail on it.
Recommends:     python3-pillow
Recommends:     python3-numpy
Recommends:     python3-scipy
Recommends:     tesseract
Recommends:     poppler-utils

%description
BigLinux multimedia helpers: the video and audio converters (GTK4/libadwaita
with ffmpeg backends) and the PDF OCR plus webcam tools.

%prep
%setup -q -c -T
for a in video-converter audio-converter ocrpdf bigcam; do
    mkdir -p "$a" && tar -xf "%{_sourcedir}/$a.tar.gz" -C "$a" --strip-components=1
done

%install
for d in video-converter audio-converter ocrpdf bigcam; do
    [ -d "$d/usr" ] && cp -a "$d/usr/." "%{buildroot}/usr/"
    [ -d "$d/etc" ] && cp -a "$d/etc/." "%{buildroot}/etc/"
done

%files
%{_bindir}/*
%{_datadir}/biglinux/
%{_datadir}/applications/*.desktop
%{_datadir}/icons/hicolor/*/apps/*.svg
