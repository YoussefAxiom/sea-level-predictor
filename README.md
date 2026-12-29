# Sea Level Predictor

freeCodeCamp **Data Analysis with Python**, project 5: read the CSIRO adjusted sea level series, fit two lines, and predict the level in 2050.

![Rise in Sea Level](sea_level_plot.png)

## What it does

- Loads `epa-sea-level.csv` (the file freeCodeCamp ships with the project) and drops the rows with no value.
- Fits a least-squares line on **all years since 1880** and another on **2000 onwards**, and extends both to 2050.
- Draws the scatter, both fits and the 2050 marker, and writes `sea_level_plot.png`.
- Prints the slopes and both predictions, so the plot is not the only output.

Real run:

```
data: 134 rows, 1880-2013
slope over all years: 0.063 in/year
slope since 2000:     0.1664 in/year
prediction for 2050, fit on all years: 10.18 inches
prediction for 2050, fit from 2000:   15.38 inches
plot written to sea_level_plot.png
```

```bash
pip install -r requirements.txt
python sea_level_predictor.py        # prints the numbers and writes the plot
python -m unittest test_sea_level.py # 8 tests
```

## Why two lines

The whole-series fit says the sea rises about 0.063 inches a year; the fit from 2000 says 0.166 inches a year, more than two and a half times faster. The 2050 prediction differs by five inches depending on which line you trust, and that gap is the point of the project: a regression is a statement about the window you chose, not a fact about the future.

## Interview question

**Why does the same data give two different 2050 predictions here, and which one would you put in front of a decision maker?**

Because a linear fit is only valid inside the window it was fitted on, and the recent window has a steeper slope. Putting one number in front of a decision maker hides the assumption, so the honest version is both lines, the two slopes, and the sentence "this assumes the last two decades continue". A single prediction invites a false precision the data does not support.

---

# متنبئ منسوب البحر

مشروع freeCodeCamp الخامس في **Data Analysis with Python**: قراءة سلسلة منسوب البحر، وتوفيق خطين، والتنبؤ بمستوى 2050.

**بيعمل إيه:** يقرأ `epa-sea-level.csv` (الملف اللي freeCodeCamp بتوفره مع المشروع) ويستبعد الصفوف الفاضية، ويوفّق خط أقل مربعات على كل السنوات من 1880 وخط تاني من 2000، ويمدّ الاتنين لـ2050، ويرسم النقاط والخطين وعلامة 2050 ويكتب `sea_level_plot.png`، ويطبع الميلين والتنبؤين.

**ليه خطين:** التوفيق على كل السلسلة يقول إن البحر بيعلى 0.063 بوصة في السنة، والتوفيق من 2000 يقول 0.166 بوصة في السنة — أكتر من مرتين ونص. الفرق بين التنبؤين ٥ بوصات تقريبًا، والفرق ده هو مغزى المشروع: الانحدار كلام عن نافذة البيانات اللي اخترتها، مش حقيقة عن المستقبل.

## سؤال مقابلة

**ليه نفس البيانات بتدي تنبؤين مختلفين لـ2050، وأنهي واحد تحطه قدام صاحب قرار؟**

لأن الخط المستقيم صالح جوه النافذة اللي اتوفّق عليها بس، والنافذة الحديثة ميلها أشد. حط رقم واحد قدام صاحب قرار بيخفي الافتراض؛ النسخة الأمينة هي الخطين والميلين وجملة "ده بافتراض إن العقدين الأخيرين يكملوا بنفس المعدل". تنبؤ واحد بيدّعي دقة البيانات مش بتدعمها.
