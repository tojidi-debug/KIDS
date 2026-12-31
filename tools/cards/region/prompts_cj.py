H='Soft, warm, gentle storybook illustration painted in smooth pastel watercolor and colored pencil texture, clean and simple, bright daytime, the same cozy look as a modern Korean picture book. Vertical 4:5 picture. '
T=' Only these three things, nothing else. The top 45% of the picture is empty pale blue sky with one or two soft clouds. No people, no text, no letters, no signs, no logos.'
TC=' Only these things, nothing else. The top 60% of the picture is empty pale blue sky with a few soft clouds; everything sits low at the bottom. No people, no text, no letters, no signs, no logos.'
S={
'cj_f1_0':'A low row of small old city restaurant buildings with tiled roofs at the bottom, and in the front a plate of grilled chicken skewers.',
'cj_f1_1':'A tiny old corner restaurant with a low roof and a small charcoal grill by the door, plain city houses behind it, and in the front a plate of grilled chicken skewers and a pot of spicy red braised chicken stew.',
'cj_f1_2':'An old two-story neighborhood restaurant building with a plain front, a quiet street behind it, and in the front a bowl of milky white beef bone soup with sliced green onion and a small dish of radish kimchi.',
'cj_f1_3':'A small plain one-story restaurant with a sliding door, low city houses behind it, and in the front a wide metal pot of whole chicken soup with green onion and a plate of dumplings.',
'cj_f1_4':'The ground floor shop front of a brick apartment building, tall apartments behind it, and in the front a round grill with very thick slices of pork belly and a side of lettuce.',
'cj_f1_5':'A small neat noodle shop with a wooden front and a cloth curtain at the door, a gentle sloping street behind it, and in the front a bowl of clear ramen with a slice of yellow citron, a soft egg and sliced pork.',
'cj_f2_0':'An old red brick western-style house with a small terrace low at the bottom, and in the front a plate of pasta.',
'cj_f2_1':'An old two-story red brick western-style house with arched windows and a small terrace with garden tables, green trees behind it, and in the front a plate of tomato pasta and a small dessert.',
'cj_f2_2':'A small traditional Korean tiled-roof house used as a restaurant, a low stone wall behind it, and in the front a pot of braised whole kimchi with pork and a rolled omelet.',
'cj_f2_3':'A tiny old snack shop right beside a railway track with a crossing gate, the rails behind it, and in the front a plate of red rice cake tteokbokki with fried snacks.',
'cj_f2_4':'A plain old neighborhood soup restaurant with a wide front window, city houses behind it, and in the front a steaming stone bowl of pork and sausage soup with a dish of salted shrimp.',
'cj_f2_5':'A small one-story restaurant in a narrow alley, low houses behind it, and in the front a plate of large sliced stuffed Korean sausage and a bowl of soup.',
'cj_c1_0':'A quiet alley with a small cafe and an old low apartment building at the bottom, and in the front a cup of hand drip coffee.',
'cj_c1_1':'A small quiet cafe with a wooden door and a big window in a narrow alley, low brick houses behind it, and in the front a glass coffee dripper over a cup and a small bag of coffee beans.',
'cj_c1_2':'A small bright cafe with a white front and a bench outside, a gentle street behind it, and in the front a glass of iced almond latte and a slice of cream cheese cake.',
'cj_c1_3':'A cozy little cafe on the ground floor of an old long curved apartment building, the old apartment behind it, and in the front a record player with a vinyl record and a cup of drip coffee.',
'cj_c1_4':'An old long curved apartment building with small shops below, a narrow market alley beside it, and in the front a small coffee roasting machine with a cup of coffee and a tall iced frappe.',
'cj_c1_5':'A tiny standing espresso bar with a narrow counter by an open window, a city street behind it, and in the front two small espresso cups on saucers and a slice of dark chocolate cake.',
'cj_c2_0':'A two-story brick cafe building with large windows low at the bottom, and in the front a cup of latte and a small cake.',
'cj_c2_1':'A two-story cafe building with a vintage brick front and big windows, a quiet side street behind it, and in the front a cup of coffee and a square of tiramisu.',
'cj_c2_2':'A large old two-story house turned into a bakery cafe with a wide yard and wooden deck, trees behind it, and in the front a basket of fresh baked bread and a cup of coffee.',
'cj_c2_3':'A small modern cafe with a glass front on a sloping street, low houses behind it, and in the front a glass of milk tea and a loaf of small salt bread.',
'cj_c2_4':'A small dessert cafe on the ground floor of an apartment shop row, tall apartments behind it, and in the front a glass jar of banana pudding and an iced latte.',
'cj_c2_5':'A cafe with a street terrace and round tables under leafy trees along a stone-wall road, the old stone wall behind it, and in the front a cup of cappuccino and a small pastry.',
'cj_g1_0':'An old red brick church with a pointed bell tower on a small hill low at the bottom, with green trees around it.',
'cj_g1_1':'An old red brick Gothic church with a pointed bell tower on a small green hill, bare winter trees behind it, and a stone stairway in the front.',
'cj_g1_2':'A quiet city park with a tall stone memorial tower, a sunken square courtyard with high red brick walls open to the sky behind it, and a wide lawn in the front.',
'cj_g1_3':'An old red brick school building used as a memorial hall, a running track and green field behind it, and in the front a laurel wreath and a pair of old running shoes.',
'cj_g1_4':'A dignified two-story western-style stone house with a rounded bay front and tall windows, large modern buildings behind it, and a small front yard with a tree in the front.',
'cj_g1_5':'A modern museum building with a wide entrance, city buildings behind it, and in the front an old wooden plow, a straw basket and a sheaf of rice.',
'cj_g2_0':'A Korean palace hall with a tiled roof and a stone terrace low at the bottom, with pine trees around it.',
'cj_g2_1':'A Korean palace main hall with a double tiled roof on a wide stone terrace, a wooded hill behind it, and a wide empty stone courtyard in the front.',
'cj_g2_2':'A simple cream-colored 1930s modern building with a round tower on top, on a hill, bare trees behind it, and in the front a small old rain gauge on a stone stand and a white weather instrument box.',
'cj_g2_3':'A two-story red brick western house with a wide wooden porch and tall windows, a big old ginkgo tree behind it, and a small garden path in the front.',
'cj_g2_4':'A small red brick house with a steep roof and ivy on the walls, a quiet hillside alley behind it, and in the front a small garden with an old violin on a bench.',
'cj_g2_5':'A two-story red brick western building with arched arcades on both floors, a quiet alley with trees behind it, and a small lawn in the front.',
}
def prompt(k): return H+S[k]+(TC if k.endswith('_0') else T)
if __name__=='__main__':
    import json,sys; print(json.dumps({k:prompt(k) for k in S},ensure_ascii=False))
