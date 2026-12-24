//! Fig. 3 material plates, band panels in the Fig. 2 style.
//!
//! - Top row: current structure/moment artwork, cropped from the freshly
//!   generated material plate (only the structure row, no hidden band text)
//!   and kept at the same width.
//! - Bottom row: the same PAW band data (CoPS3 15 k x 26 bands,
//!   MnPSe3 20 k x 29 bands, E - E_f in eV, Sz in hbar) redrawn as larger
//!   panels with the Fig. 2 vertical +/0/- spin color bars; the y range is
//!   -0.3 to 0.05 eV with ticks at -0.3, -0.2, -0.1, 0.
//!
//! Usage: plot_fig3 <data_dir> <previous_fig3.pdf> <out.pdf>

use std::{
    collections::BTreeMap,
    env,
    fmt::Write as FmtWrite,
    fs,
    path::{Path, PathBuf},
    process::Command,
};

fn rgb(v: f64) -> [u8; 3] {
    let pts = if v < 0.0 {
        [
            [198.0, 202.0, 210.0],
            [110.0, 161.0, 255.0],
            [27.0, 77.0, 221.0],
            [0.0, 31.0, 140.0],
        ]
    } else {
        [
            [198.0, 202.0, 210.0],
            [255.0, 130.0, 137.0],
            [229.0, 15.0, 46.0],
            [170.0, 0.0, 26.0],
        ]
    };
    let t = v.abs().min(1.0) * 3.0;
    let i = (t.floor() as usize).min(2);
    std::array::from_fn(|j| (pts[i][j] + (t - i as f64) * (pts[i + 1][j] - pts[i][j])) as u8)
}

struct BandData {
    x: Vec<f64>,
    bands: Vec<Vec<(f64, f64)>>,
    peak: f64,
}

fn read_bands(path: &Path) -> BandData {
    let text = fs::read_to_string(path).unwrap();
    let mut rows: BTreeMap<usize, Vec<(usize, f64, f64, f64)>> = BTreeMap::new();
    for (line_no, line) in text.lines().enumerate() {
        if line_no == 0 || line.trim().is_empty() {
            continue;
        }
        let c: Vec<&str> = line.split(',').collect();
        let k: usize = c[1].parse().unwrap();
        let rank: usize = c[2].parse().unwrap();
        let x: f64 = c[3].parse().unwrap();
        let e: f64 = c[4].parse().unwrap();
        let s: f64 = c[5].parse().unwrap();
        rows.entry(rank).or_default().push((k, x, e, s));
    }

    let mut x_ref: Option<Vec<f64>> = None;
    let mut bands = Vec::new();
    let mut peak = 0.0_f64;
    for (_, mut v) in rows {
        v.sort_by_key(|t| t.0);
        if x_ref.is_none() {
            x_ref = Some(v.iter().map(|t| t.1).collect());
        }
        let xr = x_ref.as_ref().unwrap();
        assert_eq!(v.len(), xr.len(), "each band must sample every k point");
        for t in &v {
            assert!((xr[t.0] - t.1).abs() < 1e-9, "inconsistent k mesh");
            if t.2 >= -0.3 {
                peak = peak.max(t.3.abs());
            }
        }
        bands.push(v.iter().map(|t| (t.2, t.3)).collect());
    }
    BandData {
        x: x_ref.unwrap(),
        bands,
        peak,
    }
}

fn write_bands_pdf(data: &BandData, out: &Path, w: f64, h: f64, e_min: f64, e_max: f64) {
    let x0 = data.x[0];
    let x1 = *data.x.last().unwrap();
    let mut segs: Vec<(f64, f64, f64, f64, f64)> = Vec::new();
    for band in &data.bands {
        for i in 0..band.len() - 1 {
            let (e0, s0) = band[i];
            let (e1, s1) = band[i + 1];
            if (e0 < e_min - 0.15 && e1 < e_min - 0.15)
                || (e0 > e_max + 0.15 && e1 > e_max + 0.15)
            {
                continue;
            }
            let px0 = w * (data.x[i] - x0) / (x1 - x0);
            let px1 = w * (data.x[i + 1] - x0) / (x1 - x0);
            let py0 = h * (e0 - e_min) / (e_max - e_min);
            let py1 = h * (e1 - e_min) / (e_max - e_min);
            segs.push((px0, py0, px1, py1, 0.5 * (s0 + s1)));
        }
    }
    segs.sort_by(|a, b| a.4.abs().partial_cmp(&b.4.abs()).unwrap());

    let mut commands = format!("q 0 0 {w} {h} re W n 1 J 0.78 w ");
    for (x0, y0, x1, y1, sm) in segs {
        let [r, g, b] = rgb(sm / data.peak).map(|v| v as f64 / 255.0);
        writeln!(
            commands,
            "{r:.3} {g:.3} {b:.3} RG {x0:.4} {y0:.4} m {x1:.4} {y1:.4} l S"
        )
        .unwrap();
    }
    commands.push_str("Q");

    let mut pdf = String::from("%PDF-1.4\n");
    let mut off = Vec::new();
    for obj in [
        "<</Type/Catalog/Pages 2 0 R>>".to_string(),
        "<</Type/Pages/Kids[3 0 R]/Count 1>>".to_string(),
        format!("<</Type/Page/Parent 2 0 R/MediaBox[0 0 {w} {h}]/Contents 4 0 R/Resources<<>>>>"),
        format!(
            "<</Length {}>>\nstream\n{}\nendstream",
            commands.len(),
            commands
        ),
    ] {
        off.push(pdf.len());
        writeln!(pdf, "{} 0 obj\n{}\nendobj", off.len(), obj).unwrap();
    }
    let xref = pdf.len();
    pdf.push_str("xref\n0 5\n0000000000 65535 f \n");
    for p in off {
        writeln!(pdf, "{p:010} 00000 n ").unwrap();
    }
    write!(
        pdf,
        "trailer\n<</Size 5/Root 1 0 R>>\nstartxref\n{xref}\n%%EOF\n"
    )
    .unwrap();
    fs::write(out, pdf).unwrap();
}

fn write_vbar(dir: &Path) {
    let mut vbar = b"P6\n16 512\n255\n".to_vec();
    for j in 0..512 {
        let v = 1.0 - (j as f64) / 255.5;
        let c = rgb(v);
        for _ in 0..16 {
            vbar.extend_from_slice(&c);
        }
    }
    fs::write(dir.join("vbar.ppm"), vbar).unwrap();
    let st = Command::new("convert")
        .current_dir(dir)
        .args(["vbar.ppm", "vbar.png"])
        .status()
        .unwrap();
    assert!(st.success(), "convert failed for vbar");
}

fn draw_vertical_cbar(out: &mut String, x: f64, y0: f64, h: f64) {
    let w = 4.4_f64;
    let ymid = y0 + 0.5 * h;
    let y1 = y0 + h;
    writeln!(
        out,
        r"\node[anchor=south west,outer sep=0pt] at ({x:.2},{y0:.2}){{\includegraphics[width={w:.2}bp,height={h:.2}bp]{{vbar.png}}}};"
    )
    .unwrap();
    writeln!(
        out,
        r"\draw[line width=0.48bp] ({x:.2},{y0:.2}) rectangle ({:.2},{y1:.2});",
        x + w
    )
    .unwrap();
    for (yt, lbl) in [(y1, "$+$"), (ymid, "$0$"), (y0, "$-$")] {
        writeln!(
            out,
            r"\draw[line width=0.45bp] ({:.2},{yt:.2})--++(-1.4,0);",
            x + w
        )
        .unwrap();
        writeln!(
            out,
            r"\node[anchor=west,font=\fontsize{{10bp}}{{11bp}}\selectfont] at ({:.2},{yt:.2}){{{lbl}}};",
            x + w + 1.5
        )
        .unwrap();
    }
    writeln!(
        out,
        r"\node[anchor=south,font=\fontsize{{10bp}}{{11bp}}\selectfont] at ({:.2},{:.2}){{$s_z$}};",
        x + 0.5 * w + 1.0,
        y1 + 2.2
    )
    .unwrap();
}

#[allow(clippy::too_many_arguments)]
fn draw_band_panel(
    out: &mut String,
    data: &BandData,
    bx0: f64,
    bx1: f64,
    by0: f64,
    by1: f64,
    left_labels: bool,
    draw_cbar: bool,
    xlabels: [&str; 3],
    band_pdf: &str,
    e_min: f64,
    e_max: f64,
) {
    let xd0 = data.x[0];
    let xd1 = *data.x.last().unwrap();
    let px = |x: f64| bx0 + (bx1 - bx0) * (x - xd0) / (xd1 - xd0);
    let py = |e: f64| by0 + (by1 - by0) * (e - e_min) / (e_max - e_min);
    let gamma = px(data.x[data.x.len() / 2]);

    // Guide line at Gamma, behind the bands.
    writeln!(
        out,
        r"\draw[guide,line width=0.48bp] ({gamma:.2},{by0:.2})--({gamma:.2},{by1:.2});"
    )
    .unwrap();

    // Coloured bands (the PDF is generated by write_bands_pdf).
    writeln!(
        out,
        r"\node[anchor=south west,outer sep=0pt] at ({bx0:.2},{by0:.2}){{\includegraphics[width={:.2}bp,height={:.2}bp]{{{band_pdf}}}}};",
        bx1 - bx0,
        by1 - by0
    )
    .unwrap();

    // Frame.
    writeln!(
        out,
        r"\draw[ink,line width=0.72bp] ({bx0:.2},{by0:.2}) rectangle ({bx1:.2},{by1:.2});"
    )
    .unwrap();

    // x ticks and high-symmetry labels.
    for (x, lbl) in [(bx0, xlabels[0]), (gamma, xlabels[1]), (bx1, xlabels[2])] {
        writeln!(
            out,
            r"\draw[line width=0.58bp] ({x:.2},{by0:.2})--++(0,2.4) ({x:.2},{by1:.2})--++(0,-2.4);"
        )
        .unwrap();
        writeln!(
            out,
            r"\node[anchor=base,font=\fontsize{{10bp}}{{11bp}}\selectfont] at ({x:.2},{:.2}){{{lbl}}};",
            by0 - 12.5
        )
        .unwrap();
    }

    // y ticks and (left panel only) labels.
    for &yt in &[-0.3_f64, -0.2, -0.1, 0.0] {
        let y = py(yt);
        writeln!(
            out,
            r"\draw[line width=0.58bp] ({bx0:.2},{y:.2})--++(2.4,0) ({bx1:.2},{y:.2})--++(-2.4,0);"
        )
        .unwrap();
        if left_labels {
            let lbl = if yt < 0.0 {
                format!("$-{:.1}$", -yt)
            } else {
                "$0$".to_string()
            };
            writeln!(
                out,
                r"\node[anchor=east,font=\fontsize{{10bp}}{{11bp}}\selectfont] at ({:.2},{y:.2}){{{lbl}}};",
                bx0 - 2.0
            )
            .unwrap();
        }
    }
    if left_labels {
        writeln!(
            out,
            r"\node[rotate=90,font=\fontsize{{10bp}}{{11bp}}\selectfont] at (5.0,{:.2}){{$E-E_f$ (eV)}};",
            0.5 * (by0 + by1)
        )
        .unwrap();
    }

    if draw_cbar {
        draw_vertical_cbar(out, bx1 + 2.0, by0 + 2.0, by1 - by0 - 4.0);
    }
}

fn main() {
    let args: Vec<String> = env::args().collect();
    assert!(
        args.len() == 4 || args.len() == 6,
        "Usage: plot_fig3 <data_dir> <topstrip.pdf> <out.pdf> [<cops3_fs.pdf> <mnpse3_fs.pdf>]"
    );
    let data_dir = Path::new(&args[1]);
    let orig_pdf = Path::new(&args[2]);
    let out_pdf = Path::new(&args[3]);
    let fs_pdfs: Option<(PathBuf, PathBuf)> = if args.len() == 6 {
        Some((PathBuf::from(&args[4]), PathBuf::from(&args[5])))
    } else {
        None
    };

    let cop = read_bands(&data_dir.join("cops3_bands.csv"));
    let mn = read_bands(&data_dir.join("mnpse3_bands.csv"));
    assert_eq!(cop.x.len(), 15);
    assert_eq!(mn.x.len(), 20);
    assert_eq!(cop.bands.len(), 26);
    assert_eq!(mn.bands.len(), 29);
    assert!((cop.peak - 0.196).abs() < 1e-6, "CoPS3 peak {}", cop.peak);
    assert!((mn.peak - 0.0295).abs() < 1e-6, "MnPSe3 peak {}", mn.peak);
    println!(
        "CoPS3 {} k x {} bands, peak {:.4}; MnPSe3 {} k x {} bands, peak {:.4}",
        cop.x.len(),
        cop.bands.len(),
        cop.peak,
        mn.x.len(),
        mn.bands.len(),
        mn.peak
    );

    let tmp_out = Command::new("mktemp").arg("-d").output().unwrap();
    assert!(tmp_out.status.success());
    let tmp = Path::new(std::str::from_utf8(&tmp_out.stdout).unwrap().trim());

    for i in 0..8 {
        let name = format!("atom{i}.png");
        fs::copy(orig_pdf.join(&name), tmp.join(&name)).unwrap();
    }
    if let Some((cop_fs, mn_fs)) = &fs_pdfs {
        fs::copy(cop_fs, tmp.join("fs_cops3.pdf")).unwrap();
        fs::copy(mn_fs, tmp.join("fs_mnpse3.pdf")).unwrap();
    }

    let e_min = -0.3_f64;
    let e_max = 0.05_f64;
    let y_shift = if fs_pdfs.is_some() { 96.0_f64 } else { 0.0 };
    let bx0 = 28.0_f64;
    let bx1 = 118.0_f64;
    let bx2 = 138.0_f64;
    let bx3 = 228.0_f64;
    let by0 = 20.0_f64 + y_shift;
    let by1 = 110.0_f64 + y_shift;

    write_bands_pdf(
        &cop,
        &tmp.join("bands_cops3.pdf"),
        bx1 - bx0,
        by1 - by0,
        e_min,
        e_max,
    );
    write_bands_pdf(
        &mn,
        &tmp.join("bands_mnpse3.pdf"),
        bx3 - bx2,
        by1 - by0,
        e_min,
        e_max,
    );
    write_vbar(tmp);

    let mut tex = String::new();
    tex.push_str(
        r"\documentclass[tikz,border=0pt]{standalone}
\usepackage{mathptmx}
\usepackage{graphicx}
\begin{document}
\begin{tikzpicture}[x=1bp,y=1bp,inner sep=0pt,font=\fontsize{10bp}{11bp}\selectfont]
\definecolor{ink}{HTML}{15191E}
\definecolor{guide}{HTML}{999DA3}
",
    );
    writeln!(
        tex,
        r"\path[use as bounding box](-2,33) rectangle (245,{:.4});",
        197.8 + y_shift
    )
    .unwrap();
    tex.push_str("\\begin{scope}[overlay]\n");

    tex.push_str(r"
\node at (73,248.5){\includegraphics[width=106bp]{atom0.png}};
\node at (183,248.5){\includegraphics[width=106bp]{atom1.png}};
\node[anchor=base west] at (1.8,285){(a)};
\node[anchor=base west] at (123.8,285){(c)};
\newcommand{\elementkey}[2]{\raisebox{.3bp}{\includegraphics[width=6bp]{atom#1.png}}\, #2}
\node[anchor=base] at (73,285){\elementkey{2}{Co}\quad\elementkey{3}{P}\quad\elementkey{4}{S}};
\node[anchor=base] at (183,285){\elementkey{5}{Mn}\quad\elementkey{6}{P}\quad\elementkey{7}{Se}};
");


    draw_band_panel(
        &mut tex,
        &cop,
        bx0,
        bx1,
        by0,
        by1,
        true,
        false,
        ["$-X$", r"$\Gamma$", "$X$"],
        "bands_cops3.pdf",
        e_min,
        e_max,
    );
    draw_band_panel(
        &mut tex,
        &mn,
        bx2,
        bx3,
        by0,
        by1,
        false,
        true,
        ["$K$", r"$\Gamma$", "$K'$"],
        "bands_mnpse3.pdf",
        e_min,
        e_max,
    );

    // Panel tags share the existing s_z-label row above the band frames,
    // so they do not add a blank row and do not cover the band data.
    for (x, t) in [(1.8, "(b)"), (123.78, "(d)")] {
        writeln!(
            tex,
            r"\node[anchor=base west,ink,font=\fontsize{{10bp}}{{11bp}}\selectfont] at ({x:.1},{:.2}){{{t}}};",
            by1 + 1.0
        )
        .unwrap();
    }

    if fs_pdfs.is_some() {
        let fs_center = 65.5_f64;
        let fs_label_y = 89.5_f64;
        writeln!(
            tex,
            r"\node[anchor=west,outer sep=0pt] at ({:.2},{fs_center:.2}){{\includegraphics[width=92.7bp]{{fs_cops3.pdf}}}};",
            bx0 - 1.35
        )
        .unwrap();
        writeln!(
            tex,
            r"\node[anchor=west,outer sep=0pt] at ({:.2},{fs_center:.2}){{\includegraphics[width=92.7bp]{{fs_mnpse3.pdf}}}};",
            bx2 + 0.65
        )
        .unwrap();
        for (x, t) in [(1.8, "(e)"), (123.78, "(f)")] {
            writeln!(
                tex,
                r"\node[anchor=base west,ink,font=\fontsize{{10bp}}{{11bp}}\selectfont] at ({x:.1},{:.2}){{{t}}};",
                fs_label_y
            )
            .unwrap();
        }
        writeln!(tex, r"\node[anchor=east] at ({},{fs_center}){{$-X$}};
\node[anchor=west] at ({},{fs_center}){{$X$}};", bx0 - 2., bx1 + 2.).unwrap();
        draw_vertical_cbar(&mut tex, bx3 + 2.0, 37.5, 56.0);
    }

    tex.push_str(
        r"\end{scope}
\end{tikzpicture}
\end{document}
",
    );

    fs::write(tmp.join("plate.tex"), tex).unwrap();
    let build = Command::new("pdflatex")
        .current_dir(tmp)
        .args(["-interaction=nonstopmode", "-halt-on-error", "plate.tex"])
        .output()
        .unwrap();
    assert!(
        build.status.success(),
        "pdflatex failed:\n{}",
        String::from_utf8_lossy(&build.stdout)
    );
    fs::copy(tmp.join("plate.pdf"), out_pdf).unwrap();
    println!("Build directory: {}", tmp.display());
    println!("Wrote {}", out_pdf.display());
}
