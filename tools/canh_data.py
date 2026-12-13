# Dữ liệu 20 cảnh cho kênh cặp chị em (nguồn duy nhất; CANH.md và prompt được sinh từ đây).
# Mỗi cảnh: nhóm, tên, bối cảnh (EN), trang phục (EN), ánh sáng (EN), 3 tư thế (EN): ảnh 1 toàn thân, ảnh 2 tương tác, ảnh 3 cận.

CHAR = ("WOMAN A (black hair in a high messy bun, see-through wispy bangs, small beauty mark under the left eye, "
        "bold cherry-red lipstick, small silver hoop earrings) and WOMAN B (long dark-brown hair in big loose waves, "
        "soft smile, deep red lipstick, pearl drop earrings). Both are adult Vietnamese women about 22 years old.")

# Tính cách (Joy 13/12): Linh (A) vui vẻ, dễ thương; Duyên (B) lạnh lùng, sang chảnh. Ghép vào MỌI prompt, ưu tiên hơn tư thế.
MOOD = ("Personalities and expressions (these override any smile or laugh mentioned in the pose): WOMAN A is the cheerful, "
        "cute one: bright open smile or playful face (wink, pout, puffed cheeks, peace sign), lively body language, looks "
        "warm and bubbly. WOMAN B is the cool, elegant, aloof one: calm composed face, at most a faint confident half-smile "
        "or a subtle smirk, chin slightly raised, relaxed eyelids, poised straight posture, graceful hands, looks classy "
        "and a little distant; she never laughs or grins widely. The contrast between the two moods must be clear.")

STYLE = ("Candid smartphone photo, vertical 9:16 portrait. Natural phone-camera look, realistic skin with a light beauty "
         "filter, gentle film grain. Tasteful and non-sexual, relaxed natural poses, no focus on the chest. Correct anatomy and furniture; "
         "bodies continue naturally to the frame edges, no cut-off or empty band. No text, no watermark, no logo.")

GOLDEN = "Late-afternoon golden-hour sun from the left, warm light on their faces, long soft shadows."

AODAI = "both wearing a traditional long white Vietnamese ao dai with white silk trousers, modest and elegant"
SOMI = ("both wearing a Vietnamese school-style uniform: crisp white short-sleeve button shirt with a small embroidered "
        "badge on the chest, knee-length navy pleated skirt, white socks and white sneakers")
DOAN = ("both wearing the light-blue Vietnamese youth union short-sleeve shirt with a small round union badge on the "
        "chest, navy trousers, white sneakers")
THEDUC = ("both wearing a Vietnamese school PE uniform (Joy 13/12 likes this look): light sky-blue short-sleeve polo shirt "
          "with a navy V-collar, navy sleeve cuffs with two thin white stripes and a small school badge, black track pants "
          "with two white side stripes, white sneakers. Makeup for this look: bold DEEP RED lipstick, a little darker "
          "than usual, on both women")

SCENES = [
    # nhóm, tên, bối cảnh, trang phục, ánh sáng, [tư thế 1, 2, 3]
    ("Áo dài", "Hành lang tường vàng",
     "the open corridor of an old Vietnamese school building: pale yellow walls, green wooden window shutters, a row of white columns, a big flame tree outside",
     AODAI, GOLDEN,
     ["They stand side by side leaning on the corridor railing, full body. WOMAN A tilts her head and makes a cheeky pouting face at the camera, WOMAN B laughs and looks at WOMAN A.",
      "They walk side by side along the corridor, the ao dai flaps moving in a light breeze. WOMAN B holds two notebooks against her chest and smiles softly, WOMAN A turns back toward the camera with a playful grin.",
      "Close-up from the chest up: WOMAN B rests her chin on WOMAN A's shoulder from behind, both look straight at the camera, WOMAN A winks."]),
    ("Áo dài", "Sân trường hàng phượng, xe đạp",
     "a Vietnamese schoolyard with old flame trees and a low yellow school building behind, two vintage bicycles with front baskets parked under a tree",
     AODAI, GOLDEN,
     ["WOMAN B sits sideways on the rear rack of a parked bicycle, WOMAN A stands holding the handlebar and pretends to ride off, both laughing, full body.",
      "WOMAN A tucks a small red flame-tree flower behind WOMAN B's ear, WOMAN B smiles shyly, three-quarter body.",
      "Close-up: both crouch under the tree side by side making a small heart with their fingers toward the camera."]),
    ("Áo dài", "Cầu thang gỗ, nắng qua cửa sổ",
     "an old wooden staircase inside a French-colonial Vietnamese school building, tall wooden window with sunbeams falling across the steps, cream walls",
     AODAI, "Warm late-afternoon sunbeams through the tall window, dramatic soft light and shadow stripes on the stairs.",
     ["WOMAN A sits two steps above WOMAN B on the staircase, both turned toward the camera, WOMAN A resting her elbows on her knees, full body.",
      "WOMAN B walks down the stairs holding the railing, WOMAN A behind her playfully pulls the tail of WOMAN B's ao dai, both laughing.",
      "Close-up in the sunbeam: WOMAN A covers WOMAN B's eyes from behind with both hands, WOMAN B grins."]),
    ("Áo dài", "Ven hồ, nón lá",
     "a quiet tree-lined lakeside path in Hanoi with old willow trees and a low stone edge, no signs",
     AODAI + ", each holding a traditional conical non la hat", GOLDEN,
     ["They walk side by side along the lakeside path, WOMAN B holds her non la against her hip, WOMAN A holds hers above her head as a sunshade, full body.",
      "WOMAN A hides half her face behind her non la and peeks at the camera, WOMAN B laughs beside her.",
      "Close-up: both faces framed together inside one non la held by WOMAN B, soft smiles."]),
    ("Áo dài", "Kỷ yếu tung giấy",
     "the middle of a Vietnamese schoolyard with a flagpole and a yellow school building behind, white paper scraps floating in the air",
     AODAI, GOLDEN,
     ["Both jump with arms up throwing handfuls of white paper scraps into the air, full body, joyful.",
      "They stand back to back with arms crossed, playful confident expressions, three-quarter body.",
      "Close-up: they press their cheeks together, WOMAN A pouts, WOMAN B laughs, paper scraps around."]),
    ("Áo dài", "Xe máy phố đêm",
     "an old Hanoi street at night with warm yellow street lamps, small shop fronts with blurred lights, a parked vintage scooter",
     AODAI + ", WOMAN A wearing an open light cardigan over it",
     "Night street lighting: warm street lamps and soft bokeh lights behind them, gentle glow on their faces.",
     ["WOMAN B sits sideways on the parked scooter, WOMAN A stands beside her leaning on the seat, both looking at the camera, full body.",
      "WOMAN A holds two cups of iced tea and hands one to WOMAN B, both laughing, three-quarter body.",
      "Close-up under the street lamp: WOMAN B rests her head on WOMAN A's shoulder, WOMAN A gives a soft cheeky smile."]),
    ("Sơ mi", "Bậc thềm cột đỏ (nhà)",
     "the concrete steps of an old Vietnamese school building: pale yellow walls, a pillar covered in glossy red vertical tiles, white windows with iron bars, a bit of blue sky",
     SOMI, GOLDEN,
     ["They sit side by side on the steps, WOMAN A leans toward WOMAN B with a playful smile, WOMAN B looks off to the side with a soft smile, full body.",
      "They stand next to the red tiled pillar, WOMAN A puts one hand on her hip and makes a cheeky pouting face, WOMAN B rests her head on WOMAN A's shoulder.",
      "Close-up: both peek out from behind the red tiled pillar, one face above the other, smiling at the camera."]),
    ("Sơ mi", "Lớp học trống",
     "an empty Vietnamese classroom: rows of old wooden desks, a clean dark-green chalkboard with nothing written on it, ceiling fans, windows with sunlight",
     SOMI, "Warm late-afternoon sunlight streaming through the windows onto the desks.",
     ["WOMAN A sits on top of a desk swinging her legs, WOMAN B sits on the chair in front turned around facing her, both laughing, full body.",
      "WOMAN B pretends to study with an open notebook, WOMAN A leans over her shoulder and pokes her cheek with a pen.",
      "Close-up: both rest their chins on their folded arms on the desk, faces side by side, looking at the camera."]),
    ("Sơ mi", "Nhà xe",
     "a Vietnamese school bicycle parking shed with a corrugated metal roof and rows of bicycles and electric bikes",
     SOMI, "Golden-hour sun cutting in from the side of the shed, light stripes on the ground.",
     ["WOMAN A sits on the seat of a parked bicycle, WOMAN B stands holding the handlebar as if scolding her playfully, full body.",
      "Both bend down to unlock a bicycle, WOMAN A looks up at the camera with a grin.",
      "Close-up: WOMAN B puts a bicycle helmet on WOMAN A's head, WOMAN A pouts."]),
    ("Sơ mi", "Căng tin trà sữa",
     "a small Vietnamese school canteen with plastic stools, a counter with snacks and drinks, simple tiled walls",
     SOMI, "Soft warm afternoon light from the open doorway.",
     ["They sit on low plastic stools at a small table with two cups of milk tea, WOMAN A holds her cup up to the camera, full body.",
      "WOMAN A tries to sip from WOMAN B's cup, WOMAN B pulls it away laughing.",
      "Close-up: both hold their milk tea cups next to their cheeks, smiling."]),
    ("Sơ mi", "Cổng trường tan học",
     "outside a Vietnamese school gate in the late afternoon, a street food cart with rice paper snacks, motorbikes blurred in the background",
     SOMI, GOLDEN,
     ["They stand next to the snack cart, WOMAN B holds a paper bag of rice paper salad, WOMAN A points at it excitedly, full body.",
      "WOMAN A feeds WOMAN B a bite with chopsticks, both laughing.",
      "Close-up: both stand under a tree near the gate, WOMAN A flashes a V sign, WOMAN B smiles softly."]),
    ("Sơ mi", "Thư viện cũ",
     "an old school library with tall wooden bookshelves, a long wooden table, a green desk lamp, dust in the sunlight",
     SOMI + ", plus a thin navy necktie", "Warm afternoon sunbeams through a high window, dust particles glowing.",
     ["WOMAN B reaches for a book on a high shelf, WOMAN A holds the ladder below and looks at the camera, full body.",
      "They sit at the long table, WOMAN A hides behind an open book and peeks over it at WOMAN B.",
      "Close-up: they share one open book, faces close together, WOMAN B smiles, WOMAN A pouts."]),
    ("Sơ mi", "Mưa chiều dưới mái hiên",
     "under the tiled roof eave of an old yellow school building during a light afternoon rain, wet ground reflecting light",
     SOMI, "Soft overcast light with a warm glow breaking through the rain clouds.",
     ["They stand under the eave watching the rain, WOMAN A holds out one hand to catch raindrops, full body.",
      "They share one transparent umbrella and step out into the drizzle, WOMAN B holds the umbrella, WOMAN A laughs.",
      "Close-up under the umbrella: both look up at the camera, a few raindrops on the umbrella."]),
    ("Áo Đoàn", "Sân cờ",
     "a Vietnamese schoolyard with a tall flagpole, the red Vietnamese national flag high in the background, yellow school building",
     DOAN, GOLDEN,
     ["They stand side by side in the schoolyard, WOMAN A gives a cheerful salute, WOMAN B smiles, full body.",
      "They hold a rolled banner between them, laughing as the wind lifts their hair.",
      "Close-up: both smile at the camera, the flag softly blurred behind them."]),
    ("Áo Đoàn", "Trồng cây tình nguyện",
     "a green park area next to a school with fresh soil, small young trees, watering cans and shovels",
     DOAN, GOLDEN,
     ["WOMAN A holds a small young tree while WOMAN B pats the soil around it, both looking at the camera, full body.",
      "WOMAN B pretends to water WOMAN A with a watering can, WOMAN A dodges laughing.",
      "Close-up: both crouch next to the young tree, WOMAN A has a small smudge of soil on her cheek, WOMAN B laughs."]),
    ("Thể dục", "Sân bóng chuyền",
     "an outdoor school volleyball court with a net, painted lines, trees and a yellow building behind",
     THEDUC, GOLDEN,
     ["WOMAN A holds a volleyball on her hip, WOMAN B stands next to her with her arms crossed, confident smiles, full body.",
      "WOMAN B jumps to hit the ball over the net, WOMAN A cheers beside her.",
      "Close-up: both sit on the court edge, sweaty and happy, WOMAN A drinks from a water bottle, WOMAN B smiles at the camera."]),
    ("Thể dục", "Đường chạy",
     "a school running track with red lanes and white lines, bleachers and trees in the background",
     THEDUC, GOLDEN,
     ["They jog side by side toward the camera, WOMAN A slightly ahead turning back with a grin, full body.",
      "WOMAN B bends over catching her breath, WOMAN A hands her a towel.",
      "Close-up: they lie back on the grass beside the track, heads close together, laughing at the camera above."]),
    ("Thời trang", "Đà Lạt đồi thông",
     "a pine hill in Da Lat with tall pine trees, misty soft background, a small wooden fence",
     "both in cozy fashion: WOMAN A in a cream cable-knit sweater and long brown skirt, WOMAN B in a beige trench coat over a white turtleneck and jeans",
     "Soft misty late-afternoon light with a warm glow.",
     ["They walk along the wooden fence among the pines, WOMAN B holds a cup of hot coffee, full body.",
      "WOMAN A wraps her scarf around both of their necks, both laughing.",
      "Close-up: both blow warm breath into their cupped hands, smiling at the camera."]),
    ("Thời trang", "Noel quán cà phê",
     "a cozy Vietnamese cafe decorated for Christmas: a Christmas tree with warm fairy lights, red and gold ornaments, wooden tables",
     "both in modest Christmas outfits: WOMAN A in a red knit sweater and white skirt, WOMAN B in a cream sweater with a red ribbon in her hair",
     "Warm indoor fairy-light glow with soft bokeh.",
     ["They stand next to the Christmas tree holding small wrapped gifts, smiling at the camera, full body.",
      "WOMAN A places a Santa hat on WOMAN B's head, WOMAN B laughs.",
      "Close-up: both hold mugs of hot cocoa near their faces, fairy lights blurred behind."]),
    ("Thời trang", "Tết hoa đào",
     "a Vietnamese Tet flower street with pink peach blossom branches, yellow apricot flowers and red lanterns",
     "both in modest Tet ao dai: WOMAN A in a red ao dai with gold patterns, WOMAN B in a pink ao dai",
     "Bright soft spring afternoon light.",
     ["They stand under the peach blossom branches holding red lucky envelopes, smiling at the camera, full body.",
      "WOMAN B smells a blossom branch, WOMAN A teasingly holds a red envelope out of her reach.",
      "Close-up: both faces framed by peach blossoms, WOMAN A winks, WOMAN B smiles."]),
    ("Đi chơi", "Cà phê cuối tuần",
     "a stylish Saigon street-side cafe on a sunny weekend morning: cream facade, green awning, small round marble tables, rattan chairs, potted plants, a quiet tree-lined street behind",
     "in trendy Gen Z weekend outfits like young Vietnamese women wear to cafes with friends today, matching their personalities: WOMAN A (cute) in a white smocked strapless tube top with tiny pink flowers, a light-denim high-waisted mini skirt, white chunky sneakers, a pastel-pink mini shoulder bag and a white claw clip with a small bow; WOMAN B (chic) in a black fitted strapless top, high-waisted cream wide-leg tailored trousers, black pointed mules, oval sunglasses, a black mini top-handle bag and delicate gold jewelry",
     "Bright soft morning sunlight with gentle shadows from the trees.",
     ["Full body: they walk side by side toward the cafe on the sidewalk; WOMAN A swings her tote and waves at the camera, WOMAN B walks a step ahead holding her handbag, looking past the camera coolly.",
      "At the marble table: WOMAN A holds up her iced latte with a peace sign and a big grin, WOMAN B sits cross-legged with her coffee cup, glancing sideways at WOMAN A with a faint unimpressed half-smile.",
      "Close-up from the waist up: WOMAN A leans her cheek on WOMAN B's shoulder making a cute pout, WOMAN B keeps a composed elegant face looking straight at the camera, sunglasses pushed up on her head."]),
    ("Đi chơi", "Cà phê váy trắng đôi",
     "an outdoor cafe terrace in a modern Saigon city plaza with green hedges, a lawn, a red-brick walkway and city buildings behind",
     "in matching trendy outfits: white strapless twist-front mini dresses, thin delicate gold necklaces, small black quilted shoulder bags with no logo; WOMAN B (chic) wears a plain beige baseball cap with no logo, WOMAN A (cute) has a big beige satin bow on her bun",
     "Soft bright overcast daylight.",
     ["They sit close at a round marble table; WOMAN B holds a glass of iced orange tea toward the camera, WOMAN A leans her head on WOMAN B's shoulder with eyes closed and a sweet smile.",
      "Full body on the red-brick walkway: WOMAN B walks ahead adjusting her cap, cool and composed, not smiling; WOMAN A hooks her arm and laughs, swinging her bag.",
      "Close-up selfie from the chest up taken by WOMAN A with her phone at arm's length: WOMAN A makes a finger heart and a bright cute smile, WOMAN B rests her chin on her own hand with a faint cool half-smile."]),
    ("Trường học", "Giờ thể dục trong lớp",
     "an empty Vietnamese classroom before PE class: cream walls, ceiling fans, rows of wooden desks and benches, soft daylight from side windows",
     THEDUC + ". WOMAN A adds a black bow scrunchie to her messy bun",
     "Soft natural indoor daylight, slightly moody tones.",
     ["Both sit side by side on a wooden desk, knees together: WOMAN A runs one hand through her hair and looks at the camera with a playful wink; WOMAN B rests a finger on her chin, cool and composed, a faint half-smile.",
      "Both sit on the desk and press both hands to their cheeks: WOMAN A puffs her cheeks into a big cute pout, WOMAN B makes a small reluctant pout with a cool side glance, as if forced to join.",
      "Close-up from the waist up: WOMAN A leans toward WOMAN B and pokes her cheek with a big grin; WOMAN B keeps a calm elegant face looking straight at the camera, deep red lips clearly visible."]),
]

# Thứ tự đăng gợi ý (số cảnh), xen kẽ nhóm; Noel quanh 24/12, Tết vào tháng 1–2.
ORDER = [1, 7, 14, 2, 8, 19, 3, 10, 21, 16, 6, 9, 13, 4, 11, 15, 5, 12, 17, 18, 20]
