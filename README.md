# burulas_proje

A fullscreen Python **Kivy** UI prototype built for a **BURULAŞ** public transit trip screen flow, demonstrating screen switching over high-resolution visual mockups using Kivy's `ScreenManager`.

---

## Repository Structure

| File | Responsibility |
| :--- | :--- |
| `burulas_proje/burulas_app.py` | Main Kivy application (`Uygulamam`) configuring fullscreen display, `ScreenManager`, and three screen classes (`AnaEkran`, `YolculuklarımBos`, `YolculuklarımDolu`). |
| `burulas_proje/ana_ekran.png` | Home screen UI mockup image displayed by `AnaEkran`. |
| `burulas_proje/seferlerim_bos.png` | Empty trips view mockup displayed by `YolculuklarımBos`. |
| `burulas_proje/seferlerim_dolu.png` | Populated trips view mockup displayed by `YolculuklarımDolu`. |

---

## Screen Flow

1. **`AnaEkran` (`main`)**: Displays `ana_ekran.png` stretched to fullscreen with an interactive button (`size=(518, 143)`, `pos=(540, 487)`) bound to transition to `yolculuklarim`.
2. **`YolculuklarımBos` (`yolculuklarim`)**: Displays the empty trips state (`seferlerim_bos.png`).
3. **`YolculuklarımDolu`**: Screen class implemented for populated trip listings (`seferlerim_dolu.png`), ready to be registered on the `ScreenManager`.

---

## Requirements & Running

- **Python 3**
- **Kivy**:
  ```bash
  pip install kivy
  ```

Run from inside the `burulas_proje/` directory so relative PNG asset paths resolve correctly:

```bash
cd burulas_proje
python burulas_app.py
```
