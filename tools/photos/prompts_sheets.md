# Part 1 写真プロンプト（6分割シート用）

1ブロックを1回貼る → 出てきた1枚を `split_grid.py` で切り分ける。
コマの順は 左上→右→次の段。`--ids` にはブロック見出しの並びをそのまま使う。

## シート1：l1-01 l1-02 l1-03 l1-04 l1-05 l1-06

```
Create ONE image that is a 3-column by 2-row grid of six separate, independent photographs of equal size (each 4:3 landscape), separated by thin plain white gutters and a plain white outer margin. No captions, no numbers, no text anywhere. Each panel is a different scene; do not let people or objects cross between panels. Photorealistic documentary-style photograph in the style of a TOEIC Part 1 test photo. Natural lighting, neutral everyday setting, a single clear subject, people shown full-body or from the side/back, faces small and not the focus, ordinary business-casual clothes. No text, no signs, no logos, no watermark. 4:3 landscape, sharp focus, realistic proportions.

Panel 1 (top-left): The photograph must clearly show this exact situation: "A man is typing on a laptop at his desk."
Panel 2 (top-center): The photograph must clearly show this exact situation: "Two people are shaking hands."
Panel 3 (top-right): The photograph must clearly show this exact situation: "A woman is watering a plant."
Panel 4 (bottom-left): The photograph must clearly show this exact situation: "Boxes are stacked on top of each other in a warehouse."
Panel 5 (bottom-center): The photograph must clearly show this exact situation: "Several people are crossing the street."
Panel 6 (bottom-right): The photograph must clearly show this exact situation: "A waiter is placing a plate on the table."
```

切り分け: `python3 tools/photos/split_grid.py sheet1.png --ids l1-01 l1-02 l1-03 l1-04 l1-05 l1-06`

## シート2：l1-07 l1-08 l1-09 l1-10 l1-11 l1-12

```
Create ONE image that is a 3-column by 2-row grid of six separate, independent photographs of equal size (each 4:3 landscape), separated by thin plain white gutters and a plain white outer margin. No captions, no numbers, no text anywhere. Each panel is a different scene; do not let people or objects cross between panels. Photorealistic documentary-style photograph in the style of a TOEIC Part 1 test photo. Natural lighting, neutral everyday setting, a single clear subject, people shown full-body or from the side/back, faces small and not the focus, ordinary business-casual clothes. No text, no signs, no logos, no watermark. 4:3 landscape, sharp focus, realistic proportions.

Panel 1 (top-left): The photograph must clearly show this exact situation: "Bicycles are parked in a row."
Panel 2 (top-center): The photograph must clearly show this exact situation: "A man is reaching for a book on a shelf."
Panel 3 (top-right): The photograph must clearly show this exact situation: "A group of people is looking at a screen during a meeting."
Panel 4 (bottom-left): The photograph must clearly show this exact situation: "A woman is talking on the phone while taking notes."
Panel 5 (bottom-center): The photograph must clearly show this exact situation: "A worker is climbing a ladder."
Panel 6 (bottom-right): The photograph must clearly show this exact situation: "Cars are parked next to each other in a parking lot."
```

切り分け: `python3 tools/photos/split_grid.py sheet2.png --ids l1-07 l1-08 l1-09 l1-10 l1-11 l1-12`

## シート3：l1-13 l1-14 l1-15 l1-16 l1-17 l1-18

```
Create ONE image that is a 3-column by 2-row grid of six separate, independent photographs of equal size (each 4:3 landscape), separated by thin plain white gutters and a plain white outer margin. No captions, no numbers, no text anywhere. Each panel is a different scene; do not let people or objects cross between panels. Photorealistic documentary-style photograph in the style of a TOEIC Part 1 test photo. Natural lighting, neutral everyday setting, a single clear subject, people shown full-body or from the side/back, faces small and not the focus, ordinary business-casual clothes. No text, no signs, no logos, no watermark. 4:3 landscape, sharp focus, realistic proportions.

Panel 1 (top-left): The photograph must clearly show this exact situation: "A clerk is stocking items on the shelf."
Panel 2 (top-center): The photograph must clearly show this exact situation: "A person is sitting on a bench in the park."
Panel 3 (top-right): A delivery worker in a yellow safety vest and hard hat carrying a cardboard box toward the open back of a white box truck that already holds several stacked boxes, loading dock.
Panel 4 (bottom-left): The photograph must clearly show this exact situation: "A person is pulling a suitcase."
Panel 5 (bottom-center): The photograph must clearly show this exact situation: "A man is making copies at a machine."
Panel 6 (bottom-right): The photograph must clearly show this exact situation: "A woman is sweeping the floor with a broom."
```

切り分け: `python3 tools/photos/split_grid.py sheet3.png --ids l1-13 l1-14 l1-15 l1-16 l1-17 l1-18`

## シート4：l1-19 l1-20 l1-21 l1-22 l1-23 l1-24

```
Create ONE image that is a 3-column by 2-row grid of six separate, independent photographs of equal size (each 4:3 landscape), separated by thin plain white gutters and a plain white outer margin. No captions, no numbers, no text anywhere. Each panel is a different scene; do not let people or objects cross between panels. Photorealistic documentary-style photograph in the style of a TOEIC Part 1 test photo. Natural lighting, neutral everyday setting, a single clear subject, people shown full-body or from the side/back, faces small and not the focus, ordinary business-casual clothes. No text, no signs, no logos, no watermark. 4:3 landscape, sharp focus, realistic proportions.

Panel 1 (top-left): The photograph must clearly show this exact situation: "A man is mowing the lawn."
Panel 2 (top-center): The photograph must clearly show this exact situation: "Two people are playing tennis on a court."
Panel 3 (top-right): The photograph must clearly show this exact situation: "A woman is painting a wall with a roller."
Panel 4 (bottom-left): The photograph must clearly show this exact situation: "A man is repairing a bicycle tire."
Panel 5 (bottom-center): The photograph must clearly show this exact situation: "A chef is chopping vegetables on a counter."
Panel 6 (bottom-right): The photograph must clearly show this exact situation: "A barista is making a cup of coffee."
```

切り分け: `python3 tools/photos/split_grid.py sheet4.png --ids l1-19 l1-20 l1-21 l1-22 l1-23 l1-24`

## シート5：l1-25 l1-26 l1-27 l1-28 l1-29 l1-30

```
Create ONE image that is a 3-column by 2-row grid of six separate, independent photographs of equal size (each 4:3 landscape), separated by thin plain white gutters and a plain white outer margin. No captions, no numbers, no text anywhere. Each panel is a different scene; do not let people or objects cross between panels. Photorealistic documentary-style photograph in the style of a TOEIC Part 1 test photo. Natural lighting, neutral everyday setting, a single clear subject, people shown full-body or from the side/back, faces small and not the focus, ordinary business-casual clothes. No text, no signs, no logos, no watermark. 4:3 landscape, sharp focus, realistic proportions.

Panel 1 (top-left): The photograph must clearly show this exact situation: "A man is reading a newspaper on the train."
Panel 2 (top-center): The photograph must clearly show this exact situation: "A woman is jogging along the riverside path."
Panel 3 (top-right): The photograph must clearly show this exact situation: "A woman is pushing a shopping cart down the aisle."
Panel 4 (bottom-left): The photograph must clearly show this exact situation: "The people are walking under umbrellas in the rain."
Panel 5 (bottom-center): The photograph must clearly show this exact situation: "A woman is signing a document at the counter."
Panel 6 (bottom-right): The photograph must clearly show this exact situation: "A man is loading luggage into the trunk of a car."
```

切り分け: `python3 tools/photos/split_grid.py sheet5.png --ids l1-25 l1-26 l1-27 l1-28 l1-29 l1-30`

## シート6：l1-31 l1-32 l1-33 l1-34 l1-35 l1-36

```
Create ONE image that is a 3-column by 2-row grid of six separate, independent photographs of equal size (each 4:3 landscape), separated by thin plain white gutters and a plain white outer margin. No captions, no numbers, no text anywhere. Each panel is a different scene; do not let people or objects cross between panels. Photorealistic documentary-style photograph in the style of a TOEIC Part 1 test photo. Natural lighting, neutral everyday setting, a single clear subject, people shown full-body or from the side/back, faces small and not the focus, ordinary business-casual clothes. No text, no signs, no logos, no watermark. 4:3 landscape, sharp focus, realistic proportions.

Panel 1 (top-left): The photograph must clearly show this exact situation: "The students are sitting in rows, listening to a lecture."
Panel 2 (top-center): The photograph must clearly show this exact situation: "A librarian is arranging books on a cart."
Panel 3 (top-right): The photograph must clearly show this exact situation: "A man is arranging chairs in a row for a meeting."
Panel 4 (bottom-left): The photograph must clearly show this exact situation: "A man is digging a hole in the ground."
Panel 5 (bottom-center): The photograph must clearly show this exact situation: "Two men are carrying a table together."
Panel 6 (bottom-right): The photograph must clearly show this exact situation: "A woman is vacuuming the carpet."
```

切り分け: `python3 tools/photos/split_grid.py sheet6.png --ids l1-31 l1-32 l1-33 l1-34 l1-35 l1-36`

## シート7：l1-37 l1-38 l1-39 l1-40 l1-41 l1-42

```
Create ONE image that is a 3-column by 2-row grid of six separate, independent photographs of equal size (each 4:3 landscape), separated by thin plain white gutters and a plain white outer margin. No captions, no numbers, no text anywhere. Each panel is a different scene; do not let people or objects cross between panels. Photorealistic documentary-style photograph in the style of a TOEIC Part 1 test photo. Natural lighting, neutral everyday setting, a single clear subject, people shown full-body or from the side/back, faces small and not the focus, ordinary business-casual clothes. No text, no signs, no logos, no watermark. 4:3 landscape, sharp focus, realistic proportions.

Panel 1 (top-left): The photograph must clearly show this exact situation: "A man is repairing a pipe under the sink."
Panel 2 (top-center): The photograph must clearly show this exact situation: "A woman is boarding the bus."
Panel 3 (top-right): The photograph must clearly show this exact situation: "A woman is hanging a picture on the wall."
Panel 4 (bottom-left): The photograph must clearly show this exact situation: "A man is painting a fence."
Panel 5 (bottom-center): The photograph must clearly show this exact situation: "The colleagues are reviewing documents at the table."
Panel 6 (bottom-right): The photograph must clearly show this exact situation: "A woman is taking a photograph of a building."
```

切り分け: `python3 tools/photos/split_grid.py sheet7.png --ids l1-37 l1-38 l1-39 l1-40 l1-41 l1-42`

## シート8：l1-43 l1-44 l1-45 l1-46 l1-47 l1-48

```
Create ONE image that is a 3-column by 2-row grid of six separate, independent photographs of equal size (each 4:3 landscape), separated by thin plain white gutters and a plain white outer margin. No captions, no numbers, no text anywhere. Each panel is a different scene; do not let people or objects cross between panels. Photorealistic documentary-style photograph in the style of a TOEIC Part 1 test photo. Natural lighting, neutral everyday setting, a single clear subject, people shown full-body or from the side/back, faces small and not the focus, ordinary business-casual clothes. No text, no signs, no logos, no watermark. 4:3 landscape, sharp focus, realistic proportions.

Panel 1 (top-left): The photograph must clearly show this exact situation: "A man is fishing by the lake."
Panel 2 (top-center): The photograph must clearly show this exact situation: "A man is riding a bicycle down the street."
Panel 3 (top-right): The photograph must clearly show this exact situation: "A woman is setting up chairs around a table for an event."
Panel 4 (bottom-left): The photograph must clearly show this exact situation: "A man is unpacking a box in the office."
Panel 5 (bottom-center): The photograph must clearly show this exact situation: "The people are standing in line at the counter."
Panel 6 (bottom-right): The photograph must clearly show this exact situation: "A worker is measuring a wall with a tape measure."
```

切り分け: `python3 tools/photos/split_grid.py sheet8.png --ids l1-43 l1-44 l1-45 l1-46 l1-47 l1-48`

## シート9：l1-49 l1-50 l1-51 l1-52 l1-53 l1-54

```
Create ONE image that is a 3-column by 2-row grid of six separate, independent photographs of equal size (each 4:3 landscape), separated by thin plain white gutters and a plain white outer margin. No captions, no numbers, no text anywhere. Each panel is a different scene; do not let people or objects cross between panels. Photorealistic documentary-style photograph in the style of a TOEIC Part 1 test photo. Natural lighting, neutral everyday setting, a single clear subject, people shown full-body or from the side/back, faces small and not the focus, ordinary business-casual clothes. No text, no signs, no logos, no watermark. 4:3 landscape, sharp focus, realistic proportions.

Panel 1 (top-left): Two businessmen in an office shaking hands firmly in front of a large window, both standing and facing each other, hands clasped in the center of the frame.
Panel 2 (top-center): The photograph must clearly show this exact situation: "A woman is watering a plant."
Panel 3 (top-right): The photograph must clearly show this exact situation: "A man is carrying a box in a warehouse."
Panel 4 (bottom-left): The photograph must clearly show this exact situation: "Several people are seated around a table."
Panel 5 (bottom-center): A man in a blue jacket riding a red city bicycle along a city street, side view, pedaling, buildings in the background.
Panel 6 (bottom-right): The photograph must clearly show this exact situation: "Cars are parked along the street."
```

切り分け: `python3 tools/photos/split_grid.py sheet9.png --ids l1-49 l1-50 l1-51 l1-52 l1-53 l1-54`

## シート10：l1-55 l1-56 l1-57 l1-58 l1-59 l1-60

```
Create ONE image that is a 3-column by 2-row grid of six separate, independent photographs of equal size (each 4:3 landscape), separated by thin plain white gutters and a plain white outer margin. No captions, no numbers, no text anywhere. Each panel is a different scene; do not let people or objects cross between panels. Photorealistic documentary-style photograph in the style of a TOEIC Part 1 test photo. Natural lighting, neutral everyday setting, a single clear subject, people shown full-body or from the side/back, faces small and not the focus, ordinary business-casual clothes. No text, no signs, no logos, no watermark. 4:3 landscape, sharp focus, realistic proportions.

Panel 1 (top-left): The photograph must clearly show this exact situation: "A woman is pointing at a whiteboard."
Panel 2 (top-center): The photograph must clearly show this exact situation: "A man is standing between two potted plants."
Panel 3 (top-right): The photograph must clearly show this exact situation: "A man is loading a box into a car."
Panel 4 (bottom-left): The photograph must clearly show this exact situation: "People are walking along the sidewalk."
Panel 5 (bottom-center): The photograph must clearly show this exact situation: "A man is arranging items on a shelf."
Panel 6 (bottom-right): The photograph must clearly show this exact situation: "A woman is reading documents at a desk."
```

切り分け: `python3 tools/photos/split_grid.py sheet10.png --ids l1-55 l1-56 l1-57 l1-58 l1-59 l1-60`

## シート11：l1-61 l1-62 l1-63 l1-64 l1-65 l1-66

```
Create ONE image that is a 3-column by 2-row grid of six separate, independent photographs of equal size (each 4:3 landscape), separated by thin plain white gutters and a plain white outer margin. No captions, no numbers, no text anywhere. Each panel is a different scene; do not let people or objects cross between panels. Photorealistic documentary-style photograph in the style of a TOEIC Part 1 test photo. Natural lighting, neutral everyday setting, a single clear subject, people shown full-body or from the side/back, faces small and not the focus, ordinary business-casual clothes. No text, no signs, no logos, no watermark. 4:3 landscape, sharp focus, realistic proportions.

Panel 1 (top-left): The photograph must clearly show this exact situation: "A cashier is assisting a customer at a counter."
Panel 2 (top-center): The photograph must clearly show this exact situation: "Two women are shaking hands."
Panel 3 (top-right): The photograph must clearly show this exact situation: "A man is trimming a tree."
Panel 4 (bottom-left): The photograph must clearly show this exact situation: "Bicycles are parked in a row."
Panel 5 (bottom-center): A construction worker in an orange shirt and yellow hard hat standing on a step ladder, reaching up with a paint roller toward a wall in a room.
Panel 6 (bottom-right): The photograph must clearly show this exact situation: "People are standing in a line."
```

切り分け: `python3 tools/photos/split_grid.py sheet11.png --ids l1-61 l1-62 l1-63 l1-64 l1-65 l1-66`

## シート12：l1-67 l1-68 l1-69 l1-70 l1-71 l1-72

```
Create ONE image that is a 3-column by 2-row grid of six separate, independent photographs of equal size (each 4:3 landscape), separated by thin plain white gutters and a plain white outer margin. No captions, no numbers, no text anywhere. Each panel is a different scene; do not let people or objects cross between panels. Photorealistic documentary-style photograph in the style of a TOEIC Part 1 test photo. Natural lighting, neutral everyday setting, a single clear subject, people shown full-body or from the side/back, faces small and not the focus, ordinary business-casual clothes. No text, no signs, no logos, no watermark. 4:3 landscape, sharp focus, realistic proportions.

Panel 1 (top-left): The photograph must clearly show this exact situation: "A man is opening a car door."
Panel 2 (top-center): The photograph must clearly show this exact situation: "Two women are talking outdoors."
Panel 3 (top-right): The photograph must clearly show this exact situation: "A woman is working on a laptop at a desk."
Panel 4 (bottom-left): The photograph must clearly show this exact situation: "Workers are wearing hard hats at a construction site."
Panel 5 (bottom-center): The photograph must clearly show this exact situation: "A man is tending to plants in a garden."
Panel 6 (bottom-right): The photograph must clearly show this exact situation: "A woman is pushing a shopping cart."
```

切り分け: `python3 tools/photos/split_grid.py sheet12.png --ids l1-67 l1-68 l1-69 l1-70 l1-71 l1-72`

## シート13：l1-73 l1-74 l1-75 l1-76 l1-77 l1-78

```
Create ONE image that is a 3-column by 2-row grid of six separate, independent photographs of equal size (each 4:3 landscape), separated by thin plain white gutters and a plain white outer margin. No captions, no numbers, no text anywhere. Each panel is a different scene; do not let people or objects cross between panels. Photorealistic documentary-style photograph in the style of a TOEIC Part 1 test photo. Natural lighting, neutral everyday setting, a single clear subject, people shown full-body or from the side/back, faces small and not the focus, ordinary business-casual clothes. No text, no signs, no logos, no watermark. 4:3 landscape, sharp focus, realistic proportions.

Panel 1 (top-left): The photograph must clearly show this exact situation: "A librarian is arranging books on a shelf."
Panel 2 (top-center): The photograph must clearly show this exact situation: "A chef is preparing food in a kitchen."
Panel 3 (top-right): The photograph must clearly show this exact situation: "A receptionist is answering the phone."
Panel 4 (bottom-left): The photograph must clearly show this exact situation: "A man is crossing the street."
Panel 5 (bottom-center): The photograph must clearly show this exact situation: "Two men are shaking hands outside a building."
Panel 6 (bottom-right): The photograph must clearly show this exact situation: "A man is taking a photograph."
```

切り分け: `python3 tools/photos/split_grid.py sheet13.png --ids l1-73 l1-74 l1-75 l1-76 l1-77 l1-78`

## シート14：l1-79 l1-80 l1-81 l1-82 l1-83 l1-84

```
Create ONE image that is a 3-column by 2-row grid of six separate, independent photographs of equal size (each 4:3 landscape), separated by thin plain white gutters and a plain white outer margin. No captions, no numbers, no text anywhere. Each panel is a different scene; do not let people or objects cross between panels. Photorealistic documentary-style photograph in the style of a TOEIC Part 1 test photo. Natural lighting, neutral everyday setting, a single clear subject, people shown full-body or from the side/back, faces small and not the focus, ordinary business-casual clothes. No text, no signs, no logos, no watermark. 4:3 landscape, sharp focus, realistic proportions.

Panel 1 (top-left): The photograph must clearly show this exact situation: "Workers are unloading a delivery truck."
Panel 2 (top-center): The photograph must clearly show this exact situation: "A woman is giving a presentation at a podium."
Panel 3 (top-right): The photograph must clearly show this exact situation: "Two people are sitting on a park bench."
Panel 4 (bottom-left): The photograph must clearly show this exact situation: "A man is jogging along a path."
Panel 5 (bottom-center): The photograph must clearly show this exact situation: "A man is repairing a bicycle."
Panel 6 (bottom-right): The photograph must clearly show this exact situation: "People are boarding a bus."
```

切り分け: `python3 tools/photos/split_grid.py sheet14.png --ids l1-79 l1-80 l1-81 l1-82 l1-83 l1-84`

## シート15：l1-85 l1-86 l1-87 l1-88 l1-89 l1-90

```
Create ONE image that is a 3-column by 2-row grid of six separate, independent photographs of equal size (each 4:3 landscape), separated by thin plain white gutters and a plain white outer margin. No captions, no numbers, no text anywhere. Each panel is a different scene; do not let people or objects cross between panels. Photorealistic documentary-style photograph in the style of a TOEIC Part 1 test photo. Natural lighting, neutral everyday setting, a single clear subject, people shown full-body or from the side/back, faces small and not the focus, ordinary business-casual clothes. No text, no signs, no logos, no watermark. 4:3 landscape, sharp focus, realistic proportions.

Panel 1 (top-left): The photograph must clearly show this exact situation: "A man is mopping the floor."
Panel 2 (top-center): The photograph must clearly show this exact situation: "A receptionist is typing while a visitor waits."
Panel 3 (top-right): The photograph must clearly show this exact situation: "Two colleagues are reviewing documents together."
Panel 4 (bottom-left): The photograph must clearly show this exact situation: "A woman is selecting items from a shelf."
Panel 5 (bottom-center): The photograph must clearly show this exact situation: "A crane is positioned near a building under construction."
Panel 6 (bottom-right): The photograph must clearly show this exact situation: "A man is lifting a weight overhead."
```

切り分け: `python3 tools/photos/split_grid.py sheet15.png --ids l1-85 l1-86 l1-87 l1-88 l1-89 l1-90`

## シート16：l1-91 l1-92 l1-93 l1-94 l1-95 l1-96

```
Create ONE image that is a 3-column by 2-row grid of six separate, independent photographs of equal size (each 4:3 landscape), separated by thin plain white gutters and a plain white outer margin. No captions, no numbers, no text anywhere. Each panel is a different scene; do not let people or objects cross between panels. Photorealistic documentary-style photograph in the style of a TOEIC Part 1 test photo. Natural lighting, neutral everyday setting, a single clear subject, people shown full-body or from the side/back, faces small and not the focus, ordinary business-casual clothes. No text, no signs, no logos, no watermark. 4:3 landscape, sharp focus, realistic proportions.

Panel 1 (top-left): The photograph must clearly show this exact situation: "A man is reading on a bench."
Panel 2 (top-center): The photograph must clearly show this exact situation: "Two people are signing a document at a desk."
Panel 3 (top-right): The photograph must clearly show this exact situation: "A delivery person is carrying a package toward a building."
Panel 4 (bottom-left): A man in a green shirt standing beside a wooden desk, plugging a black cable into the side port of an open laptop on the desk, office with a window in the background.
Panel 5 (bottom-center): The photograph must clearly show this exact situation: "Several buildings stand next to each other."
Panel 6 (bottom-right): The photograph must clearly show this exact situation: "A woman is explaining something at a meeting table."
```

切り分け: `python3 tools/photos/split_grid.py sheet16.png --ids l1-91 l1-92 l1-93 l1-94 l1-95 l1-96`

## シート17：l1-097 l1-098 l1-099 l1-100 l1-101 l1-102

```
Create ONE image that is a 3-column by 2-row grid of six separate, independent photographs of equal size (each 4:3 landscape), separated by thin plain white gutters and a plain white outer margin. No captions, no numbers, no text anywhere. Each panel is a different scene; do not let people or objects cross between panels. Photorealistic documentary-style photograph in the style of a TOEIC Part 1 test photo. Natural lighting, neutral everyday setting, a single clear subject, people shown full-body or from the side/back, faces small and not the focus, ordinary business-casual clothes. No text, no signs, no logos, no watermark. 4:3 landscape, sharp focus, realistic proportions.

Panel 1 (top-left): The photograph must clearly show this exact situation: "A woman is walking up a staircase."
Panel 2 (top-center): The photograph must clearly show this exact situation: "A man is using a vending machine."
Panel 3 (top-right): The photograph must clearly show this exact situation: "An audience is seated facing the front."
Panel 4 (bottom-left): The photograph must clearly show this exact situation: "A woman is filing documents into a cabinet."
Panel 5 (bottom-center): The photograph must clearly show this exact situation: "A man is waiting at a traffic light."
Panel 6 (bottom-right): The photograph must clearly show this exact situation: "A woman is pulling a suitcase."
```

切り分け: `python3 tools/photos/split_grid.py sheet17.png --ids l1-097 l1-098 l1-099 l1-100 l1-101 l1-102`

## シート18：l1-103 l1-104 l1-105 l1-106 l1-107 l1-108

```
Create ONE image that is a 3-column by 2-row grid of six separate, independent photographs of equal size (each 4:3 landscape), separated by thin plain white gutters and a plain white outer margin. No captions, no numbers, no text anywhere. Each panel is a different scene; do not let people or objects cross between panels. Photorealistic documentary-style photograph in the style of a TOEIC Part 1 test photo. Natural lighting, neutral everyday setting, a single clear subject, people shown full-body or from the side/back, faces small and not the focus, ordinary business-casual clothes. No text, no signs, no logos, no watermark. 4:3 landscape, sharp focus, realistic proportions.

Panel 1 (top-left): The photograph must clearly show this exact situation: "A man is drinking coffee at his desk."
Panel 2 (top-center): The photograph must clearly show this exact situation: "A worker is emptying a trash bin."
Panel 3 (top-right): The photograph must clearly show this exact situation: "An inspector is checking items with a clipboard."
Panel 4 (bottom-left): The photograph must clearly show this exact situation: "Chairs have been stacked in the corner."
Panel 5 (bottom-center): The photograph must clearly show this exact situation: "A man is carrying a briefcase."
Panel 6 (bottom-right): The photograph must clearly show this exact situation: "A traveler is walking toward a building with luggage."
```

切り分け: `python3 tools/photos/split_grid.py sheet18.png --ids l1-103 l1-104 l1-105 l1-106 l1-107 l1-108`

## シート19：l1-109 l1-110 l1-111 l1-112 l1-113 l1-114

```
Create ONE image that is a 3-column by 2-row grid of six separate, independent photographs of equal size (each 4:3 landscape), separated by thin plain white gutters and a plain white outer margin. No captions, no numbers, no text anywhere. Each panel is a different scene; do not let people or objects cross between panels. Photorealistic documentary-style photograph in the style of a TOEIC Part 1 test photo. Natural lighting, neutral everyday setting, a single clear subject, people shown full-body or from the side/back, faces small and not the focus, ordinary business-casual clothes. No text, no signs, no logos, no watermark. 4:3 landscape, sharp focus, realistic proportions.

Panel 1 (top-left): The photograph must clearly show this exact situation: "Two people are having coffee at a table."
Panel 2 (top-center): The photograph must clearly show this exact situation: "A woman is working near a filing cabinet."
Panel 3 (top-right): The photograph must clearly show this exact situation: "A pedestrian is crossing in front of a car."
Panel 4 (bottom-left): The photograph must clearly show this exact situation: "Steps lead up to the entrance of a building."
Panel 5 (bottom-center): The photograph must clearly show this exact situation: "A woman is sitting on a bench next to her luggage."
Panel 6 (bottom-right): The photograph must clearly show this exact situation: "A speaker is addressing a small audience."
```

切り分け: `python3 tools/photos/split_grid.py sheet19.png --ids l1-109 l1-110 l1-111 l1-112 l1-113 l1-114`

## シート20：l1-115 l1-116 l1-117 l1-118 l1-119 l1-120

```
Create ONE image that is a 3-column by 2-row grid of six separate, independent photographs of equal size (each 4:3 landscape), separated by thin plain white gutters and a plain white outer margin. No captions, no numbers, no text anywhere. Each panel is a different scene; do not let people or objects cross between panels. Photorealistic documentary-style photograph in the style of a TOEIC Part 1 test photo. Natural lighting, neutral everyday setting, a single clear subject, people shown full-body or from the side/back, faces small and not the focus, ordinary business-casual clothes. No text, no signs, no logos, no watermark. 4:3 landscape, sharp focus, realistic proportions.

Panel 1 (top-left): The photograph must clearly show this exact situation: "A row of vending machines lines the wall."
Panel 2 (top-center): The photograph must clearly show this exact situation: "A man is working at his desk with coffee nearby."
Panel 3 (top-right): The photograph must clearly show this exact situation: "A traffic light stands near a building and a parked car."
Panel 4 (bottom-left): The photograph must clearly show this exact situation: "A worker is standing near a shelf and a trash bin."
Panel 5 (bottom-center): The photograph must clearly show this exact situation: "A man is standing between two parked cars."
Panel 6 (bottom-right): The photograph must clearly show this exact situation: "A man is working at a desk near a whiteboard."
```

切り分け: `python3 tools/photos/split_grid.py sheet20.png --ids l1-115 l1-116 l1-117 l1-118 l1-119 l1-120`

## シート21：l1-121 l1-122 l1-123 l1-124 l1-125 l1-126

```
Create ONE image that is a 3-column by 2-row grid of six separate, independent photographs of equal size (each 4:3 landscape), separated by thin plain white gutters and a plain white outer margin. No captions, no numbers, no text anywhere. Each panel is a different scene; do not let people or objects cross between panels. Photorealistic documentary-style photograph in the style of a TOEIC Part 1 test photo. Natural lighting, neutral everyday setting, a single clear subject, people shown full-body or from the side/back, faces small and not the focus, ordinary business-casual clothes. No text, no signs, no logos, no watermark. 4:3 landscape, sharp focus, realistic proportions.

Panel 1 (top-left): The photograph must clearly show this exact situation: "A man is sitting on a bench reading something."
Panel 2 (top-center): The photograph must clearly show this exact situation: "A traffic light stands between two buildings."
Panel 3 (top-right): The photograph must clearly show this exact situation: "A woman is reviewing a clipboard at her desk."
Panel 4 (bottom-left): The photograph must clearly show this exact situation: "A worker is climbing a ladder near a shelf."
Panel 5 (bottom-center): The photograph must clearly show this exact situation: "A man is loading luggage near a car."
Panel 6 (bottom-right): The photograph must clearly show this exact situation: "Colleagues are discussing documents at a table."
```

切り分け: `python3 tools/photos/split_grid.py sheet21.png --ids l1-121 l1-122 l1-123 l1-124 l1-125 l1-126`

## シート22：l1-127 l1-128 l1-129 l1-130 l1-131 l1-132

```
Create ONE image that is a 3-column by 2-row grid of six separate, independent photographs of equal size (each 4:3 landscape), separated by thin plain white gutters and a plain white outer margin. No captions, no numbers, no text anywhere. Each panel is a different scene; do not let people or objects cross between panels. Photorealistic documentary-style photograph in the style of a TOEIC Part 1 test photo. Natural lighting, neutral everyday setting, a single clear subject, people shown full-body or from the side/back, faces small and not the focus, ordinary business-casual clothes. No text, no signs, no logos, no watermark. 4:3 landscape, sharp focus, realistic proportions.

Panel 1 (top-left): The photograph must clearly show this exact situation: "A presenter is standing at a podium near a screen."
Panel 2 (top-center): The photograph must clearly show this exact situation: "A man is riding a bicycle past a parked one."
Panel 3 (top-right): The photograph must clearly show this exact situation: "A man is working at a desk with several items on it."
Panel 4 (bottom-left): The photograph must clearly show this exact situation: "Steps lead up toward the entrance of a building."
Panel 5 (bottom-center): The photograph must clearly show this exact situation: "A man is standing between two tall shelves."
Panel 6 (bottom-right): The photograph must clearly show this exact situation: "A man is working at a desk near a trash bin."
```

切り分け: `python3 tools/photos/split_grid.py sheet22.png --ids l1-127 l1-128 l1-129 l1-130 l1-131 l1-132`

## シート23：l1-133 l1-134 l1-135 l1-136 l1-137 l1-138

```
Create ONE image that is a 3-column by 2-row grid of six separate, independent photographs of equal size (each 4:3 landscape), separated by thin plain white gutters and a plain white outer margin. No captions, no numbers, no text anywhere. Each panel is a different scene; do not let people or objects cross between panels. Photorealistic documentary-style photograph in the style of a TOEIC Part 1 test photo. Natural lighting, neutral everyday setting, a single clear subject, people shown full-body or from the side/back, faces small and not the focus, ordinary business-casual clothes. No text, no signs, no logos, no watermark. 4:3 landscape, sharp focus, realistic proportions.

Panel 1 (top-left): The photograph must clearly show this exact situation: "A woman is sitting on a bench surrounded by trees."
Panel 2 (top-center): The photograph must clearly show this exact situation: "A car is stopped near a traffic light by a building."
Panel 3 (top-right): The photograph must clearly show this exact situation: "A woman is reaching for a file near a cabinet."
Panel 4 (bottom-left): The photograph must clearly show this exact situation: "Two suitcases are placed side by side."
Panel 5 (bottom-center): The photograph must clearly show this exact situation: "A speaker is standing quietly before an audience."
Panel 6 (bottom-right): The photograph must clearly show this exact situation: "Several coffee cups are lined up on a counter."
```

切り分け: `python3 tools/photos/split_grid.py sheet23.png --ids l1-133 l1-134 l1-135 l1-136 l1-137 l1-138`

## シート24：l1-139 l1-140 l1-141 l1-142 l1-143 l1-144

```
Create ONE image that is a 3-column by 2-row grid of six separate, independent photographs of equal size (each 4:3 landscape), separated by thin plain white gutters and a plain white outer margin. No captions, no numbers, no text anywhere. Each panel is a different scene; do not let people or objects cross between panels. Photorealistic documentary-style photograph in the style of a TOEIC Part 1 test photo. Natural lighting, neutral everyday setting, a single clear subject, people shown full-body or from the side/back, faces small and not the focus, ordinary business-casual clothes. No text, no signs, no logos, no watermark. 4:3 landscape, sharp focus, realistic proportions.

Panel 1 (top-left): The photograph must clearly show this exact situation: "A man is riding a bicycle past a building."
Panel 2 (top-center): The photograph must clearly show this exact situation: "A worker is carrying a box near a shelf."
Panel 3 (top-right): The photograph must clearly show this exact situation: "One person is seated while another holds a clipboard."
Panel 4 (bottom-left): The photograph must clearly show this exact situation: "A worker is standing near two trash bins."
Panel 5 (bottom-center): The photograph must clearly show this exact situation: "A briefcase rests on the floor near a desk."
Panel 6 (bottom-right): The photograph must clearly show this exact situation: "Chairs are stacked while a table stands nearby."
```

切り分け: `python3 tools/photos/split_grid.py sheet24.png --ids l1-139 l1-140 l1-141 l1-142 l1-143 l1-144`

## シート25：l1-145 l1-146 l1-147 l1-148 l1-149 l1-150

```
Create ONE image that is a 3-column by 2-row grid of six separate, independent photographs of equal size (each 4:3 landscape), separated by thin plain white gutters and a plain white outer margin. No captions, no numbers, no text anywhere. Each panel is a different scene; do not let people or objects cross between panels. Photorealistic documentary-style photograph in the style of a TOEIC Part 1 test photo. Natural lighting, neutral everyday setting, a single clear subject, people shown full-body or from the side/back, faces small and not the focus, ordinary business-casual clothes. No text, no signs, no logos, no watermark. 4:3 landscape, sharp focus, realistic proportions.

Panel 1 (top-left): The photograph must clearly show this exact situation: "A man is walking near the steps of a building."
Panel 2 (top-center): The photograph must clearly show this exact situation: "A man is standing between a vending machine and a trash bin."
Panel 3 (top-right): The photograph must clearly show this exact situation: "Two coworkers are seated near a filing cabinet."
Panel 4 (bottom-left): The photograph must clearly show this exact situation: "A car is parked between two trees."
Panel 5 (bottom-center): The photograph must clearly show this exact situation: "An audience faces a screen at the front of the room."
Panel 6 (bottom-right): The photograph must clearly show this exact situation: "A woman is reviewing a clipboard next to her coffee."
```

切り分け: `python3 tools/photos/split_grid.py sheet25.png --ids l1-145 l1-146 l1-147 l1-148 l1-149 l1-150`

## シート26：l1-151 l1-152 l1-153 l1-154 l1-155 l1-156

```
Create ONE image that is a 3-column by 2-row grid of six separate, independent photographs of equal size (each 4:3 landscape), separated by thin plain white gutters and a plain white outer margin. No captions, no numbers, no text anywhere. Each panel is a different scene; do not let people or objects cross between panels. Photorealistic documentary-style photograph in the style of a TOEIC Part 1 test photo. Natural lighting, neutral everyday setting, a single clear subject, people shown full-body or from the side/back, faces small and not the focus, ordinary business-casual clothes. No text, no signs, no logos, no watermark. 4:3 landscape, sharp focus, realistic proportions.

Panel 1 (top-left): A man in a yellow raincoat standing on a wet city sidewalk holding an open red umbrella over his head, rain falling, puddles on the ground.
Panel 2 (top-center): The photograph must clearly show this exact situation: "A cashier is standing at the register."
Panel 3 (top-right): The photograph must clearly show this exact situation: "A man is organizing a stack of folders."
Panel 4 (bottom-left): The photograph must clearly show this exact situation: "A man is waiting near the elevator doors."
Panel 5 (bottom-center): The photograph must clearly show this exact situation: "A man is checking a row of mailboxes."
Panel 6 (bottom-right): The photograph must clearly show this exact situation: "A woman is watering a plant with a can."
```

切り分け: `python3 tools/photos/split_grid.py sheet26.png --ids l1-151 l1-152 l1-153 l1-154 l1-155 l1-156`

## シート27：l1-157 l1-158 l1-159 l1-160 l1-161 l1-162

```
Create ONE image that is a 3-column by 2-row grid of six separate, independent photographs of equal size (each 4:3 landscape), separated by thin plain white gutters and a plain white outer margin. No captions, no numbers, no text anywhere. Each panel is a different scene; do not let people or objects cross between panels. Photorealistic documentary-style photograph in the style of a TOEIC Part 1 test photo. Natural lighting, neutral everyday setting, a single clear subject, people shown full-body or from the side/back, faces small and not the focus, ordinary business-casual clothes. No text, no signs, no logos, no watermark. 4:3 landscape, sharp focus, realistic proportions.

Panel 1 (top-left): The photograph must clearly show this exact situation: "A worker is standing near a toolbox."
Panel 2 (top-center): The photograph must clearly show this exact situation: "A man is walking with an umbrella near a building."
Panel 3 (top-right): The photograph must clearly show this exact situation: "A woman is working at a desk near a register."
Panel 4 (bottom-left): The photograph must clearly show this exact situation: "A man is holding a stack of folders near a shelf."
Panel 5 (bottom-center): The photograph must clearly show this exact situation: "An umbrella stands between two parked cars."
Panel 6 (bottom-right): The photograph must clearly show this exact situation: "A man is repairing a bicycle using tools."
```

切り分け: `python3 tools/photos/split_grid.py sheet27.png --ids l1-157 l1-158 l1-159 l1-160 l1-161 l1-162`

## シート28：l1-163 l1-164 l1-165 l1-166 l1-167 l1-168

```
Create ONE image that is a 3-column by 2-row grid of six separate, independent photographs of equal size (each 4:3 landscape), separated by thin plain white gutters and a plain white outer margin. No captions, no numbers, no text anywhere. Each panel is a different scene; do not let people or objects cross between panels. Photorealistic documentary-style photograph in the style of a TOEIC Part 1 test photo. Natural lighting, neutral everyday setting, a single clear subject, people shown full-body or from the side/back, faces small and not the focus, ordinary business-casual clothes. No text, no signs, no logos, no watermark. 4:3 landscape, sharp focus, realistic proportions.

Panel 1 (top-left): The photograph must clearly show this exact situation: "A receptionist is working at a desk near the elevator."
Panel 2 (top-center): The photograph must clearly show this exact situation: "A worker is carrying a box past a shelf."
Panel 3 (top-right): The photograph must clearly show this exact situation: "A person is sitting on a bench under an umbrella."
Panel 4 (bottom-left): The photograph must clearly show this exact situation: "A customer is standing near a cashier's desk."
Panel 5 (bottom-center): The photograph must clearly show this exact situation: "A worker is standing between a shelf and a toolbox."
Panel 6 (bottom-right): The photograph must clearly show this exact situation: "Mailboxes stand near the entrance of a building."
```

切り分け: `python3 tools/photos/split_grid.py sheet28.png --ids l1-163 l1-164 l1-165 l1-166 l1-167 l1-168`

## シート29：l1-169 l1-170 l1-171 l1-172 l1-173 l1-174

```
Create ONE image that is a 3-column by 2-row grid of six separate, independent photographs of equal size (each 4:3 landscape), separated by thin plain white gutters and a plain white outer margin. No captions, no numbers, no text anywhere. Each panel is a different scene; do not let people or objects cross between panels. Photorealistic documentary-style photograph in the style of a TOEIC Part 1 test photo. Natural lighting, neutral everyday setting, a single clear subject, people shown full-body or from the side/back, faces small and not the focus, ordinary business-casual clothes. No text, no signs, no logos, no watermark. 4:3 landscape, sharp focus, realistic proportions.

Panel 1 (top-left): The photograph must clearly show this exact situation: "A watering can sits between two potted plants."
Panel 2 (top-center): The photograph must clearly show this exact situation: "A woman is working with a laptop and folders."
Panel 3 (top-right): The photograph must clearly show this exact situation: "A mechanic is working near a car with a toolbox."
Panel 4 (bottom-left): The photograph must clearly show this exact situation: "A speaker is standing at a podium with folders nearby."
Panel 5 (bottom-center): The photograph must clearly show this exact situation: "A traveler is waiting for the elevator with luggage."
Panel 6 (bottom-right): The photograph must clearly show this exact situation: "A man is watering a tree."
```

切り分け: `python3 tools/photos/split_grid.py sheet29.png --ids l1-169 l1-170 l1-171 l1-172 l1-173 l1-174`

## シート30：l1-175 l1-176 l1-177 l1-178 l1-179 l1-180

```
Create ONE image that is a 3-column by 2-row grid of six separate, independent photographs of equal size (each 4:3 landscape), separated by thin plain white gutters and a plain white outer margin. No captions, no numbers, no text anywhere. Each panel is a different scene; do not let people or objects cross between panels. Photorealistic documentary-style photograph in the style of a TOEIC Part 1 test photo. Natural lighting, neutral everyday setting, a single clear subject, people shown full-body or from the side/back, faces small and not the focus, ordinary business-casual clothes. No text, no signs, no logos, no watermark. 4:3 landscape, sharp focus, realistic proportions.

Panel 1 (top-left): The photograph must clearly show this exact situation: "A shelf and a register stand next to each other."
Panel 2 (top-center): The photograph must clearly show this exact situation: "A man is working at a desk near a toolbox."
Panel 3 (top-right): The photograph must clearly show this exact situation: "A bicycle is parked near an open umbrella."
Panel 4 (bottom-left): The photograph must clearly show this exact situation: "Several cars are parked outside a building."
Panel 5 (bottom-center): The photograph must clearly show this exact situation: "A cashier is organizing folders near the register."
Panel 6 (bottom-right): The photograph must clearly show this exact situation: "A watering can rests near a group of trees."
```

切り分け: `python3 tools/photos/split_grid.py sheet30.png --ids l1-175 l1-176 l1-177 l1-178 l1-179 l1-180`

## シート31：l1-181 l1-182 l1-183 l1-184 l1-185 l1-186

```
Create ONE image that is a 3-column by 2-row grid of six separate, independent photographs of equal size (each 4:3 landscape), separated by thin plain white gutters and a plain white outer margin. No captions, no numbers, no text anywhere. Each panel is a different scene; do not let people or objects cross between panels. Photorealistic documentary-style photograph in the style of a TOEIC Part 1 test photo. Natural lighting, neutral everyday setting, a single clear subject, people shown full-body or from the side/back, faces small and not the focus, ordinary business-casual clothes. No text, no signs, no logos, no watermark. 4:3 landscape, sharp focus, realistic proportions.

Panel 1 (top-left): The photograph must clearly show this exact situation: "A man is working with both a laptop and folders."
Panel 2 (top-center): The photograph must clearly show this exact situation: "An elevator is located next to a building."
Panel 3 (top-right): The photograph must clearly show this exact situation: "An open umbrella stands near a shelf."
Panel 4 (bottom-left): The photograph must clearly show this exact situation: "A man is carrying luggage toward a car."
Panel 5 (bottom-center): The photograph must clearly show this exact situation: "A large audience is seated in rows."
Panel 6 (bottom-right): The photograph must clearly show this exact situation: "A cashier is drinking coffee at the counter."
```

切り分け: `python3 tools/photos/split_grid.py sheet31.png --ids l1-181 l1-182 l1-183 l1-184 l1-185 l1-186`

## シート32：l1-187 l1-188 l1-189 l1-190 l1-191 l1-192

```
Create ONE image that is a 3-column by 2-row grid of six separate, independent photographs of equal size (each 4:3 landscape), separated by thin plain white gutters and a plain white outer margin. No captions, no numbers, no text anywhere. Each panel is a different scene; do not let people or objects cross between panels. Photorealistic documentary-style photograph in the style of a TOEIC Part 1 test photo. Natural lighting, neutral everyday setting, a single clear subject, people shown full-body or from the side/back, faces small and not the focus, ordinary business-casual clothes. No text, no signs, no logos, no watermark. 4:3 landscape, sharp focus, realistic proportions.

Panel 1 (top-left): The photograph must clearly show this exact situation: "A person is walking with an umbrella near a building and a tree."
Panel 2 (top-center): The photograph must clearly show this exact situation: "A mail carrier is delivering letters to the mailboxes."
Panel 3 (top-right): The photograph must clearly show this exact situation: "A visitor is waiting while a clerk organizes folders."
Panel 4 (bottom-left): The photograph must clearly show this exact situation: "A man is standing near a toolbox and a car."
Panel 5 (bottom-center): The photograph must clearly show this exact situation: "A potted plant stands near a shelf."
Panel 6 (bottom-right): The photograph must clearly show this exact situation: "A man is surrounded by a laptop, coffee, and folders."
```

切り分け: `python3 tools/photos/split_grid.py sheet32.png --ids l1-187 l1-188 l1-189 l1-190 l1-191 l1-192`

## シート33：l1-193 l1-194 l1-195 l1-196 l1-197 l1-198

```
Create ONE image that is a 3-column by 2-row grid of six separate, independent photographs of equal size (each 4:3 landscape), separated by thin plain white gutters and a plain white outer margin. No captions, no numbers, no text anywhere. Each panel is a different scene; do not let people or objects cross between panels. Photorealistic documentary-style photograph in the style of a TOEIC Part 1 test photo. Natural lighting, neutral everyday setting, a single clear subject, people shown full-body or from the side/back, faces small and not the focus, ordinary business-casual clothes. No text, no signs, no logos, no watermark. 4:3 landscape, sharp focus, realistic proportions.

Panel 1 (top-left): The photograph must clearly show this exact situation: "A woman is holding an umbrella outside a building."
Panel 2 (top-center): The photograph must clearly show this exact situation: "A woman is carrying folders near the elevator."
Panel 3 (top-right): The photograph must clearly show this exact situation: "An umbrella stands open near a bench and a tree."
Panel 4 (bottom-left): The photograph must clearly show this exact situation: "A clerk is holding folders near a register."
Panel 5 (bottom-center): The photograph must clearly show this exact situation: "A worker is standing near a building with a toolbox."
Panel 6 (bottom-right): The photograph must clearly show this exact situation: "A clerk is working at a desk near mailboxes."
```

切り分け: `python3 tools/photos/split_grid.py sheet33.png --ids l1-193 l1-194 l1-195 l1-196 l1-197 l1-198`

## シート34：l1-199 l1-200 l1-201 l1-202 l1-203 l1-204

```
Create ONE image that is a 3-column by 2-row grid of six separate, independent photographs of equal size (each 4:3 landscape), separated by thin plain white gutters and a plain white outer margin. No captions, no numbers, no text anywhere. Each panel is a different scene; do not let people or objects cross between panels. Photorealistic documentary-style photograph in the style of a TOEIC Part 1 test photo. Natural lighting, neutral everyday setting, a single clear subject, people shown full-body or from the side/back, faces small and not the focus, ordinary business-casual clothes. No text, no signs, no logos, no watermark. 4:3 landscape, sharp focus, realistic proportions.

Panel 1 (top-left): The photograph must clearly show this exact situation: "A woman is sitting on a bench near plants and trees."
Panel 2 (top-center): The photograph must clearly show this exact situation: "A speaker is presenting near a podium and a desk."
Panel 3 (top-right): The photograph must clearly show this exact situation: "A woman is standing behind a desk with a laptop."
Panel 4 (bottom-left): The photograph must clearly show this exact situation: "A man is stocking shelves in a store."
Panel 5 (bottom-center): The photograph must clearly show this exact situation: "Cars are parked next to each other."
Panel 6 (bottom-right): The photograph must clearly show this exact situation: "Several people are gathered around a table."
```

切り分け: `python3 tools/photos/split_grid.py sheet34.png --ids l1-199 l1-200 l1-201 l1-202 l1-203 l1-204`

## シート35：l1-205 l1-206 l1-207 l1-208 l1-209 l1-210

```
Create ONE image that is a 3-column by 2-row grid of six separate, independent photographs of equal size (each 4:3 landscape), separated by thin plain white gutters and a plain white outer margin. No captions, no numbers, no text anywhere. Each panel is a different scene; do not let people or objects cross between panels. Photorealistic documentary-style photograph in the style of a TOEIC Part 1 test photo. Natural lighting, neutral everyday setting, a single clear subject, people shown full-body or from the side/back, faces small and not the focus, ordinary business-casual clothes. No text, no signs, no logos, no watermark. 4:3 landscape, sharp focus, realistic proportions.

Panel 1 (top-left): The photograph must clearly show this exact situation: "A man is walking toward a door."
Panel 2 (top-center): The photograph must clearly show this exact situation: "A man is standing between two trees."
Panel 3 (top-right): The photograph must clearly show this exact situation: "Two people are working at laptops across from each other."
Panel 4 (bottom-left): The photograph must clearly show this exact situation: "A woman is carrying a box near some shelves."
Panel 5 (bottom-center): The photograph must clearly show this exact situation: "A man is standing beside a parked car."
Panel 6 (bottom-right): The photograph must clearly show this exact situation: "People are seated in a row along a long table."
```

切り分け: `python3 tools/photos/split_grid.py sheet35.png --ids l1-205 l1-206 l1-207 l1-208 l1-209 l1-210`

## シート36：l1-211 l1-212 l1-213 l1-214 l1-215 l1-216

```
Create ONE image that is a 3-column by 2-row grid of six separate, independent photographs of equal size (each 4:3 landscape), separated by thin plain white gutters and a plain white outer margin. No captions, no numbers, no text anywhere. Each panel is a different scene; do not let people or objects cross between panels. Photorealistic documentary-style photograph in the style of a TOEIC Part 1 test photo. Natural lighting, neutral everyday setting, a single clear subject, people shown full-body or from the side/back, faces small and not the focus, ordinary business-casual clothes. No text, no signs, no logos, no watermark. 4:3 landscape, sharp focus, realistic proportions.

Panel 1 (top-left): The photograph must clearly show this exact situation: "A man is walking through a park."
Panel 2 (top-center): The photograph must clearly show this exact situation: "A man is standing between two doors."
Panel 3 (top-right): The photograph must clearly show this exact situation: "One person is standing while another is seated at the desk."
Panel 4 (bottom-left): The photograph must clearly show this exact situation: "A man is standing between two rows of shelves."
Panel 5 (bottom-center): The photograph must clearly show this exact situation: "Several cars are parked in a row."
Panel 6 (bottom-right): The photograph must clearly show this exact situation: "A man is standing in front of a window."
```

切り分け: `python3 tools/photos/split_grid.py sheet36.png --ids l1-211 l1-212 l1-213 l1-214 l1-215 l1-216`

## シート37：l1-217 l1-218 l1-219 l1-220 l1-221 l1-222

```
Create ONE image that is a 3-column by 2-row grid of six separate, independent photographs of equal size (each 4:3 landscape), separated by thin plain white gutters and a plain white outer margin. No captions, no numbers, no text anywhere. Each panel is a different scene; do not let people or objects cross between panels. Photorealistic documentary-style photograph in the style of a TOEIC Part 1 test photo. Natural lighting, neutral everyday setting, a single clear subject, people shown full-body or from the side/back, faces small and not the focus, ordinary business-casual clothes. No text, no signs, no logos, no watermark. 4:3 landscape, sharp focus, realistic proportions.

Panel 1 (top-left): The photograph must clearly show this exact situation: "A group of people is standing around a table."
Panel 2 (top-center): The photograph must clearly show this exact situation: "A man is walking near a parked car."
Panel 3 (top-right): The photograph must clearly show this exact situation: "Two people are seated at laptops near a stack of boxes."
Panel 4 (bottom-left): The photograph must clearly show this exact situation: "Two people are standing on either side of a doorway."
Panel 5 (bottom-center): The photograph must clearly show this exact situation: "A woman is sitting on a bench in a park."
Panel 6 (bottom-right): The photograph must clearly show this exact situation: "A man is giving a presentation near a whiteboard."
```

切り分け: `python3 tools/photos/split_grid.py sheet37.png --ids l1-217 l1-218 l1-219 l1-220 l1-221 l1-222`

## シート38：l1-223 l1-224 l1-225 l1-226 l1-227 l1-228

```
Create ONE image that is a 3-column by 2-row grid of six separate, independent photographs of equal size (each 4:3 landscape), separated by thin plain white gutters and a plain white outer margin. No captions, no numbers, no text anywhere. Each panel is a different scene; do not let people or objects cross between panels. Photorealistic documentary-style photograph in the style of a TOEIC Part 1 test photo. Natural lighting, neutral everyday setting, a single clear subject, people shown full-body or from the side/back, faces small and not the focus, ordinary business-casual clothes. No text, no signs, no logos, no watermark. 4:3 landscape, sharp focus, realistic proportions.

Panel 1 (top-left): The photograph must clearly show this exact situation: "A man is bending down to pick up a box."
Panel 2 (top-center): The photograph must clearly show this exact situation: "A man is walking away from a parked car."
Panel 3 (top-right): The photograph must clearly show this exact situation: "A woman is bending over near some shelves."
Panel 4 (bottom-left): The photograph must clearly show this exact situation: "Several laptops are arranged along a desk."
Panel 5 (bottom-center): The photograph must clearly show this exact situation: "A man is walking past an open door."
Panel 6 (bottom-right): The photograph must clearly show this exact situation: "Two people are sitting on separate benches."
```

切り分け: `python3 tools/photos/split_grid.py sheet38.png --ids l1-223 l1-224 l1-225 l1-226 l1-227 l1-228`

## シート39：l1-229 l1-230 l1-231 l1-232 l1-233 l1-234

```
Create ONE image that is a 3-column by 2-row grid of six separate, independent photographs of equal size (each 4:3 landscape), separated by thin plain white gutters and a plain white outer margin. No captions, no numbers, no text anywhere. Each panel is a different scene; do not let people or objects cross between panels. Photorealistic documentary-style photograph in the style of a TOEIC Part 1 test photo. Natural lighting, neutral everyday setting, a single clear subject, people shown full-body or from the side/back, faces small and not the focus, ordinary business-casual clothes. No text, no signs, no logos, no watermark. 4:3 landscape, sharp focus, realistic proportions.

Panel 1 (top-left): The photograph must clearly show this exact situation: "A man is standing between two large windows."
Panel 2 (top-center): The photograph must clearly show this exact situation: "A man is bending down among some trees."
Panel 3 (top-right): The photograph must clearly show this exact situation: "A man is standing apart from two parked cars."
Panel 4 (bottom-left): The photograph must clearly show this exact situation: "One person stands while another sits at a desk with a laptop."
Panel 5 (bottom-center): The photograph must clearly show this exact situation: "Boxes are placed on the floor near some shelves."
Panel 6 (bottom-right): The photograph must clearly show this exact situation: "A man is standing in the middle of two doorways."
```

切り分け: `python3 tools/photos/split_grid.py sheet39.png --ids l1-229 l1-230 l1-231 l1-232 l1-233 l1-234`

## シート40：l1-235 l1-236 l1-237 l1-238 l1-239 l1-240

```
Create ONE image that is a 3-column by 2-row grid of six separate, independent photographs of equal size (each 4:3 landscape), separated by thin plain white gutters and a plain white outer margin. No captions, no numbers, no text anywhere. Each panel is a different scene; do not let people or objects cross between panels. Photorealistic documentary-style photograph in the style of a TOEIC Part 1 test photo. Natural lighting, neutral everyday setting, a single clear subject, people shown full-body or from the side/back, faces small and not the focus, ordinary business-casual clothes. No text, no signs, no logos, no watermark. 4:3 landscape, sharp focus, realistic proportions.

Panel 1 (top-left): The photograph must clearly show this exact situation: "People are seated at a desk near a whiteboard."
Panel 2 (top-center): The photograph must clearly show this exact situation: "One person is sitting while another stands nearby."
Panel 3 (top-right): The photograph must clearly show this exact situation: "A man is bending down near a parked car."
Panel 4 (bottom-left): The photograph must clearly show this exact situation: "A man is standing between two rows of shelves holding a box."
Panel 5 (bottom-center): The photograph must clearly show this exact situation: "A person is sitting at a desk in front of a window."
Panel 6 (bottom-right): The photograph must clearly show this exact situation: "Two people are walking in the same direction."
```

切り分け: `python3 tools/photos/split_grid.py sheet40.png --ids l1-235 l1-236 l1-237 l1-238 l1-239 l1-240`

## シート41：l1-241 l1-242 l1-243 l1-244 l1-245 l1-246

```
Create ONE image that is a 3-column by 2-row grid of six separate, independent photographs of equal size (each 4:3 landscape), separated by thin plain white gutters and a plain white outer margin. No captions, no numbers, no text anywhere. Each panel is a different scene; do not let people or objects cross between panels. Photorealistic documentary-style photograph in the style of a TOEIC Part 1 test photo. Natural lighting, neutral everyday setting, a single clear subject, people shown full-body or from the side/back, faces small and not the focus, ordinary business-casual clothes. No text, no signs, no logos, no watermark. 4:3 landscape, sharp focus, realistic proportions.

Panel 1 (top-left): The photograph must clearly show this exact situation: "Several boxes are lined up in front of a desk."
Panel 2 (top-center): The photograph must clearly show this exact situation: "A man is standing at a podium in front of rows of seats."
Panel 3 (top-right): The photograph must clearly show this exact situation: "A man is bending down near a doorway."
Panel 4 (bottom-left): The photograph must clearly show this exact situation: "A man is standing near two parked cars."
Panel 5 (bottom-center): The photograph must clearly show this exact situation: "Two people are standing on either side of the room, facing a whiteboard."
Panel 6 (bottom-right): The photograph must clearly show this exact situation: "A man is reaching for a phone on the desk."
```

切り分け: `python3 tools/photos/split_grid.py sheet41.png --ids l1-241 l1-242 l1-243 l1-244 l1-245 l1-246`

## シート42：l1-247 l1-248 l1-249 l1-250 l1-251 l1-252

```
Create ONE image that is a 3-column by 2-row grid of six separate, independent photographs of equal size (each 4:3 landscape), separated by thin plain white gutters and a plain white outer margin. No captions, no numbers, no text anywhere. Each panel is a different scene; do not let people or objects cross between panels. Photorealistic documentary-style photograph in the style of a TOEIC Part 1 test photo. Natural lighting, neutral everyday setting, a single clear subject, people shown full-body or from the side/back, faces small and not the focus, ordinary business-casual clothes. No text, no signs, no logos, no watermark. 4:3 landscape, sharp focus, realistic proportions.

Panel 1 (top-left): The photograph must clearly show this exact situation: "A cup sits on a desk near a laptop."
Panel 2 (top-center): The photograph must clearly show this exact situation: "A man is bending down next to a box on the floor."
Panel 3 (top-right): The photograph must clearly show this exact situation: "A woman is bending over near a parked car."
Panel 4 (bottom-left): The photograph must clearly show this exact situation: "A speaker is raising a hand while standing at a podium."
Panel 5 (bottom-center): The photograph must clearly show this exact situation: "A man is walking near a window and a desk."
Panel 6 (bottom-right): The photograph must clearly show this exact situation: "Two people are sitting together on a bench between two trees."
```

切り分け: `python3 tools/photos/split_grid.py sheet42.png --ids l1-247 l1-248 l1-249 l1-250 l1-251 l1-252`

## シート43：l1-253 l1-254 l1-255 l1-256 l1-257 l1-258

```
Create ONE image that is a 3-column by 2-row grid of six separate, independent photographs of equal size (each 4:3 landscape), separated by thin plain white gutters and a plain white outer margin. No captions, no numbers, no text anywhere. Each panel is a different scene; do not let people or objects cross between panels. Photorealistic documentary-style photograph in the style of a TOEIC Part 1 test photo. Natural lighting, neutral everyday setting, a single clear subject, people shown full-body or from the side/back, faces small and not the focus, ordinary business-casual clothes. No text, no signs, no logos, no watermark. 4:3 landscape, sharp focus, realistic proportions.

Panel 1 (top-left): The photograph must clearly show this exact situation: "A man is reaching up toward a high shelf."
Panel 2 (top-center): The photograph must clearly show this exact situation: "Three cars are parked in a line near a tree."
Panel 3 (top-right): The photograph must clearly show this exact situation: "One person is typing while another raises a hand."
Panel 4 (bottom-left): The photograph must clearly show this exact situation: "A man is bending down between two windows."
Panel 5 (bottom-center): The photograph must clearly show this exact situation: "A man is sitting on a bench near a box."
Panel 6 (bottom-right): The photograph must clearly show this exact situation: "A man is raising his hand near a desk and whiteboard."
```

切り分け: `python3 tools/photos/split_grid.py sheet43.png --ids l1-253 l1-254 l1-255 l1-256 l1-257 l1-258`

## シート44：l1-259 l1-260 l1-261 l1-262 l1-263 l1-264

```
Create ONE image that is a 3-column by 2-row grid of six separate, independent photographs of equal size (each 4:3 landscape), separated by thin plain white gutters and a plain white outer margin. No captions, no numbers, no text anywhere. Each panel is a different scene; do not let people or objects cross between panels. Photorealistic documentary-style photograph in the style of a TOEIC Part 1 test photo. Natural lighting, neutral everyday setting, a single clear subject, people shown full-body or from the side/back, faces small and not the focus, ordinary business-casual clothes. No text, no signs, no logos, no watermark. 4:3 landscape, sharp focus, realistic proportions.

Panel 1 (top-left): The photograph must clearly show this exact situation: "A man is reaching up among the trees."
Panel 2 (top-center): The photograph must clearly show this exact situation: "A man is waving near a parked car."
Panel 3 (top-right): The photograph must clearly show this exact situation: "A man is standing near two boxes and a shelf."
Panel 4 (bottom-left): The photograph must clearly show this exact situation: "Two cups are placed on either side of a person at a desk."
Panel 5 (bottom-center): The photograph must clearly show this exact situation: "A man is bending down near a doorway."
Panel 6 (bottom-right): The photograph must clearly show this exact situation: "A person is sitting on a bench between two windows."
```

切り分け: `python3 tools/photos/split_grid.py sheet44.png --ids l1-259 l1-260 l1-261 l1-262 l1-263 l1-264`

## シート45：l1-265 l1-266 l1-267 l1-268 l1-269 l1-270

```
Create ONE image that is a 3-column by 2-row grid of six separate, independent photographs of equal size (each 4:3 landscape), separated by thin plain white gutters and a plain white outer margin. No captions, no numbers, no text anywhere. Each panel is a different scene; do not let people or objects cross between panels. Photorealistic documentary-style photograph in the style of a TOEIC Part 1 test photo. Natural lighting, neutral everyday setting, a single clear subject, people shown full-body or from the side/back, faces small and not the focus, ordinary business-casual clothes. No text, no signs, no logos, no watermark. 4:3 landscape, sharp focus, realistic proportions.

Panel 1 (top-left): The photograph must clearly show this exact situation: "A person is seated at a desk with a laptop near a podium."
Panel 2 (top-center): The photograph must clearly show this exact situation: "A man is raising his arm near a bench and tree."
Panel 3 (top-right): The photograph must clearly show this exact situation: "Three boxes are lined up on the floor below a shelf."
Panel 4 (bottom-left): The photograph must clearly show this exact situation: "A man is walking between a parked car and a doorway."
Panel 5 (bottom-center): The photograph must clearly show this exact situation: "A laptop and a phone are placed on a desk near a seated person."
Panel 6 (bottom-right): The photograph must clearly show this exact situation: "A person is standing and raising a hand between two benches, facing a whiteboard."
```

切り分け: `python3 tools/photos/split_grid.py sheet45.png --ids l1-265 l1-266 l1-267 l1-268 l1-269 l1-270`

## シート46：l1-271 l1-272 l1-273 l1-274 l1-275 l1-276

```
Create ONE image that is a 3-column by 2-row grid of six separate, independent photographs of equal size (each 4:3 landscape), separated by thin plain white gutters and a plain white outer margin. No captions, no numbers, no text anywhere. Each panel is a different scene; do not let people or objects cross between panels. Photorealistic documentary-style photograph in the style of a TOEIC Part 1 test photo. Natural lighting, neutral everyday setting, a single clear subject, people shown full-body or from the side/back, faces small and not the focus, ordinary business-casual clothes. No text, no signs, no logos, no watermark. 4:3 landscape, sharp focus, realistic proportions.

Panel 1 (top-left): The photograph must clearly show this exact situation: "A man is walking near a staircase."
Panel 2 (top-center): The photograph must clearly show this exact situation: "A man is bending down between two boxes near a desk."
Panel 3 (top-right): The photograph must clearly show this exact situation: "A man is raising his hand near a parked car and a tree."
Panel 4 (bottom-left): The photograph must clearly show this exact situation: "A woman is sitting on the floor between two shelves."
Panel 5 (bottom-center): The photograph must clearly show this exact situation: "A man is standing near a podium and a whiteboard."
Panel 6 (bottom-right): The photograph must clearly show this exact situation: "A man is walking past a row of three doors."
```

切り分け: `python3 tools/photos/split_grid.py sheet46.png --ids l1-271 l1-272 l1-273 l1-274 l1-275 l1-276`

## シート47：l1-277 l1-278 l1-279 l1-280 l1-281 l1-282

```
Create ONE image that is a 3-column by 2-row grid of six separate, independent photographs of equal size (each 4:3 landscape), separated by thin plain white gutters and a plain white outer margin. No captions, no numbers, no text anywhere. Each panel is a different scene; do not let people or objects cross between panels. Photorealistic documentary-style photograph in the style of a TOEIC Part 1 test photo. Natural lighting, neutral everyday setting, a single clear subject, people shown full-body or from the side/back, faces small and not the focus, ordinary business-casual clothes. No text, no signs, no logos, no watermark. 4:3 landscape, sharp focus, realistic proportions.

Panel 1 (top-left): The photograph must clearly show this exact situation: "One person is sitting while another bends down near a bench."
Panel 2 (top-center): The photograph must clearly show this exact situation: "A laptop, cup, and phone are arranged on a desk near a seated person."
Panel 3 (top-right): The photograph must clearly show this exact situation: "A person is sitting on a bench surrounded by trees."
Panel 4 (bottom-left): The photograph must clearly show this exact situation: "A man is standing between a staircase and some shelves."
Panel 5 (bottom-center): The photograph must clearly show this exact situation: "A man is bending down near a parked car, away from another car."
Panel 6 (bottom-right): The photograph must clearly show this exact situation: "A person is seated at a desk between two windows."
```

切り分け: `python3 tools/photos/split_grid.py sheet47.png --ids l1-277 l1-278 l1-279 l1-280 l1-281 l1-282`

## シート48：l1-283 l1-284 l1-285 l1-286 l1-287 l1-288

```
Create ONE image that is a 3-column by 2-row grid of six separate, independent photographs of equal size (each 4:3 landscape), separated by thin plain white gutters and a plain white outer margin. No captions, no numbers, no text anywhere. Each panel is a different scene; do not let people or objects cross between panels. Photorealistic documentary-style photograph in the style of a TOEIC Part 1 test photo. Natural lighting, neutral everyday setting, a single clear subject, people shown full-body or from the side/back, faces small and not the focus, ordinary business-casual clothes. No text, no signs, no logos, no watermark. 4:3 landscape, sharp focus, realistic proportions.

Panel 1 (top-left): The photograph must clearly show this exact situation: "A speaker is raising an arm at a podium in front of rows of benches."
Panel 2 (top-center): The photograph must clearly show this exact situation: "Three boxes are lined up beneath a shelf."
Panel 3 (top-right): The photograph must clearly show this exact situation: "A man is walking near a door and a staircase."
Panel 4 (bottom-left): The photograph must clearly show this exact situation: "A car is parked between two trees."
Panel 5 (bottom-center): The photograph must clearly show this exact situation: "A person is raising a hand near a laptop and a nearby box."
Panel 6 (bottom-right): The photograph must clearly show this exact situation: "One person is bending down while another stands near a whiteboard."
```

切り分け: `python3 tools/photos/split_grid.py sheet48.png --ids l1-283 l1-284 l1-285 l1-286 l1-287 l1-288`

## シート49：l1-289 l1-290 l1-291 l1-292 l1-293 l1-294

```
Create ONE image that is a 3-column by 2-row grid of six separate, independent photographs of equal size (each 4:3 landscape), separated by thin plain white gutters and a plain white outer margin. No captions, no numbers, no text anywhere. Each panel is a different scene; do not let people or objects cross between panels. Photorealistic documentary-style photograph in the style of a TOEIC Part 1 test photo. Natural lighting, neutral everyday setting, a single clear subject, people shown full-body or from the side/back, faces small and not the focus, ordinary business-casual clothes. No text, no signs, no logos, no watermark. 4:3 landscape, sharp focus, realistic proportions.

Panel 1 (top-left): The photograph must clearly show this exact situation: "A person is raising an arm while sitting near a bench between two trees."
Panel 2 (top-center): The photograph must clearly show this exact situation: "A man is bending down next to a box between two shelves."
Panel 3 (top-right): The photograph must clearly show this exact situation: "A man is walking between a parked car and a doorway."
Panel 4 (bottom-left): The photograph must clearly show this exact situation: "A phone and a laptop are placed on either side of a seated person's desk."
Panel 5 (bottom-center): The photograph must clearly show this exact situation: "A man is raising his arm near a staircase."
Panel 6 (bottom-right): The photograph must clearly show this exact situation: "A woman is bending down among several trees."
```

切り分け: `python3 tools/photos/split_grid.py sheet49.png --ids l1-289 l1-290 l1-291 l1-292 l1-293 l1-294`

（1問しか無い最終ブロックは、3x2のうち後ろの空きコマを使わない指示を足してください）

## シート50：l1-295

```
Create ONE image that is a 3-column by 2-row grid of six separate, independent photographs of equal size (each 4:3 landscape), separated by thin plain white gutters and a plain white outer margin. No captions, no numbers, no text anywhere. Each panel is a different scene; do not let people or objects cross between panels. Photorealistic documentary-style photograph in the style of a TOEIC Part 1 test photo. Natural lighting, neutral everyday setting, a single clear subject, people shown full-body or from the side/back, faces small and not the focus, ordinary business-casual clothes. No text, no signs, no logos, no watermark. 4:3 landscape, sharp focus, realistic proportions.

Panel 1 (top-left): The photograph must clearly show this exact situation: "A person is raising a hand near a desk and a whiteboard."
```

切り分け: `python3 tools/photos/split_grid.py sheet50.png --ids l1-295`
