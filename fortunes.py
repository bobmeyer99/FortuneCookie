# -*- coding: utf-8 -*-
"""Original fortune cookie sayings, five for each Chinese word."""

WORDS = [
    (('朋友', 'péngyou', 'friend'), [
        'An old friend is thinking of you today.',
        'A kind word from you will begin a new friendship.',
        'Someone you help this week will not forget it.',
        'The friend who makes you laugh is worth a phone call.',
        'You will find a friend in an unexpected place.']),
    (('家', 'jiā', 'home'), [
        'A happy surprise is waiting close to home.',
        'The best seat in the world is at your own table.',
        'Fixing one small thing at home will please you greatly.',
        'Laughter will fill your house soon.',
        'What you search for far away is already under your roof.']),
    (('爱', 'ài', 'love'), [
        'Love shows itself in small chores done without asking.',
        'Someone admires you more than you know.',
        'Give your full attention today; it is the finest gift.',
        'A warm heart will answer yours.',
        'Say the nice thing you are thinking.']),
    (('福', 'fú', 'good fortune'), [
        'Good luck has your address and is on the way.',
        'A lucky break will arrive dressed as an ordinary day.',
        'Fortune favors the one who gets up and tries again.',
        'Count your blessings; you will lose track happily.',
        'The next door you knock on opens easily.']),
    (('笑', 'xiào', 'smile, laugh'), [
        'Your smile will solve a problem words cannot.',
        'You will laugh so hard that someone else must explain why.',
        'A silly moment today will be remembered for years.',
        'Smile first, and the room will follow.',
        'The joke is on its way. Be ready.']),
    (('茶', 'chá', 'tea'), [
        'Sit down with a cup; the answer comes when the water cools.',
        'A quiet break will give you your best idea.',
        'Share a drink with someone and hear good news.',
        'Not every question needs an answer before breakfast.',
        'Slow afternoons hold sweet rewards.']),
    (('山', 'shān', 'mountain'), [
        'The hill looks steeper from the bottom than from halfway.',
        'You are stronger than the task in front of you.',
        'Stand firm; the wind will tire before you do.',
        'A grand view awaits after one more effort.',
        'Big things move when you carry one stone at a time.']),
    (('水', 'shuǐ', 'water'), [
        'Go around the rock instead of arguing with it.',
        'A calm answer will wash away a quarrel.',
        'Fresh ideas will flow when you stop forcing them.',
        'Gentle persistence wears down the hardest problem.',
        'A journey near water will refresh you.']),
    (('路', 'lù', 'road'), [
        'A wrong turn will show you something wonderful.',
        'The road you have been avoiding is shorter than you think.',
        'Travel is in your future, even if only across town.',
        'Take the first step; the second is already waiting.',
        'You will meet good company on your way.']),
    (('书', 'shū', 'book'), [
        'A page you read soon will change your mind for the better.',
        'You will learn something that surprises your family.',
        'The next chapter is better than the last.',
        'Ask one more question; it is the clever one.',
        'Old knowledge will prove newly useful.']),
    (('花', 'huā', 'flower'), [
        'Something you planted long ago is about to bloom.',
        'Beauty will catch your eye where you least expect it.',
        'Give flowers, or words that smell as sweet.',
        'Late bloomers often last the longest.',
        'Your effort is budding, even if you cannot see it yet.']),
    (('月', 'yuè', 'moon'), [
        'A wish made tonight deserves a plan tomorrow.',
        'Someone far away looks at the same sky and thinks of you.',
        'Even a half light is enough to find your way.',
        'Things will look rounder and brighter within the month.',
        'Your dreams are trying to tell you to go to bed earlier.']),
    (('太阳', 'tàiyáng', 'sun'), [
        'A bright morning will bring a bright idea.',
        'The cloud over your plans is moving on.',
        'Your warmth will melt a chilly attitude.',
        'Step outside; something good is out there.',
        'Sunny news will reach you before the week is over.']),
    (('风', 'fēng', 'wind'), [
        'A change is in the air, and it suits you.',
        'Set your sail now; the breeze is coming.',
        'Let the harsh remark blow past you.',
        'News travels toward you quickly.',
        'Bend today and stand tall tomorrow.']),
    (('雨', 'yǔ', 'rain'), [
        'Carry an umbrella and a good mood.',
        'A dull day will end with a pleasant surprise.',
        'What feels like a setback is watering your garden.',
        'After a small storm comes a clear understanding.',
        'Stay in and finish what you started.']),
    (('鱼', 'yú', 'fish'), [
        'Plenty is coming; make room for it.',
        'Patience will land the big one.',
        'You will soon swim comfortably in new waters.',
        'There is more than enough to share.',
        'A slippery problem will finally be caught.']),
    (('龙', 'lóng', 'dragon'), [
        'Your boldness will impress someone important.',
        'A great idea of yours deserves a loud voice.',
        'You have hidden power; today is a fine day to use it.',
        'Aim higher than feels sensible.',
        'What once frightened you will soon bore you.']),
    (('虎', 'hǔ', 'tiger'), [
        'Courage will get you what politeness could not.',
        'Watch quietly first, then move with confidence.',
        'You will defend someone and be glad you did.',
        'Your energy is returning in force.',
        'Do not be shy about asking for what you earned.']),
    (('马', 'mǎ', 'horse'), [
        'Things are about to move quickly. Hold on.',
        'You will finish ahead of schedule and enjoy the feeling.',
        'A burst of energy will clear your to-do list.',
        'Freedom to choose is coming your way.',
        'Success arrives at a gallop after a slow walk.']),
    (('猫', 'māo', 'cat'), [
        'A nap is not a waste. It is research.',
        'Curiosity will lead you somewhere delightful.',
        'You will land on your feet.',
        'Someone will choose your company above all others.',
        'What you knocked off the list will stay off.']),
    (('钱', 'qián', 'money'), [
        'A small saving will grow into a happy purchase.',
        'You will find something valuable you forgot you had.',
        'Spend on memories; they do not wear out.',
        'Check your pockets before you check your luck.',
        'A fair deal is coming to you.']),
    (('工作', 'gōngzuò', 'work'), [
        'Your careful work has not gone unnoticed.',
        'The task you dread will take ten minutes.',
        'A helper appears as soon as you begin.',
        'Finish one thing and three worries vanish.',
        'Your skill will be asked for soon.']),
    (('梦', 'mèng', 'dream'), [
        'A dream you set aside is ready for another look.',
        'Write the idea down before it flies off.',
        'What you imagine clearly, you can begin today.',
        'Your wildest plan has a sensible first step.',
        'Sleep well; tomorrow has something for you.']),
    (('心', 'xīn', 'heart'), [
        'Trust the feeling you keep coming back to.',
        'A light heart makes a heavy box easier to carry.',
        'Forgiving will free your own hands.',
        'You already know which choice makes you glad.',
        'Kindness you gave away is coming back with interest.']),
    (('天', 'tiān', 'sky, day'), [
        'Today holds one very good moment. Watch for it.',
        'There is more room to grow than you think.',
        'A clear answer arrives out of the blue.',
        'This is a better day than it first appears.',
        'Look up; you have been staring at small things.']),
    (('树', 'shù', 'tree'), [
        'Your roots are deep enough for this weather.',
        'Plant something now that you will enjoy later.',
        'Someone will find shelter in your advice.',
        'Growth you cannot measure is still growth.',
        'Branch out; a new hobby suits you.']),
    (('门', 'mén', 'door'), [
        'An invitation is coming. Say yes.',
        'Close one matter gently and another opens.',
        'A visitor will bring cheer.',
        'The chance you hope for is only one knock away.',
        'Leave room for a newcomer.']),
    (('饭', 'fàn', 'meal'), [
        'A meal shared this week will taste better than any feast.',
        'Try the dish you cannot pronounce.',
        'Someone else may offer to cook. Let them.',
        'Leftovers will bring unexpected joy.',
        'You will enjoy this cookie more than you admit.']),
    (('平安', "píng'ān", 'peace and safety'), [
        'A worry will pass without doing any harm.',
        'Calm is coming to a busy corner of your life.',
        'You will sleep soundly after settling one thing.',
        'Peace begins when you let someone else be right.',
        'All those you care about will have good days.']),
    (('健康', 'jiànkāng', 'health'), [
        'A short walk will do more than you expect.',
        'Your body thanks you for that glass of water.',
        'Fresh air holds the answer you want.',
        'Rest today and you will run tomorrow.',
        'Good habits begun now will stick.']),
    (('快乐', 'kuàilè', 'happiness'), [
        'Joy will find you while you are busy with something else.',
        'Make someone happy and keep a share for yourself.',
        'A simple pleasure is just around the corner.',
        'You will have a reason to celebrate soon.',
        'Happiness suits you. Wear it often.']),
    (('时间', 'shíjiān', 'time'), [
        'The timing will be better than you planned.',
        'A spare hour will appear. Spend it well.',
        'What is delayed is not lost.',
        'Now is a good time to make that call.',
        'In a while you will laugh about this.']),
    (('老师', 'lǎoshī', 'teacher'), [
        'Someone younger will teach you something clever.',
        'Your mistake holds a fine lesson and a funny story.',
        'Advice from an old hand will save you trouble.',
        'You explain things well; someone needs that.',
        'Listen twice and you will only work once.']),
    (('星', 'xīng', 'star'), [
        'Your talent is about to be noticed.',
        'A tiny success will light the way to a larger one.',
        'Make a wish, then make a list.',
        'You shine most when you are not trying to.',
        'Good signs are gathering in your favor.']),
    (('礼物', 'lǐwù', 'gift'), [
        'A present is headed your way, wrapped or not.',
        'Your time will be the gift someone treasures.',
        'A compliment will arrive just when needed.',
        'The mail will bring something cheerful.',
        'You have a knack others would love to borrow.']),
    (('桥', 'qiáo', 'bridge'), [
        'You will be the one who brings two people together.',
        'A short apology will repair a long silence.',
        'What seemed impossible to cross has a way over.',
        'Meet halfway and gain the whole.',
        'A new connection will prove valuable.']),
    (('云', 'yún', 'cloud'), [
        'A passing doubt will soon drift away.',
        'Take a moment to daydream; it is useful today.',
        'Your mind will clear by evening.',
        'Soft words get further than thunder.',
        'Change your view and the shape changes too.']),
    (('雪', 'xuě', 'snow'), [
        'A fresh start is falling quietly around you.',
        'Something rare and lovely will happen.',
        'Cool heads will win the day.',
        'Warm socks and good news are in your future.',
        'Tread gently; a friend needs patience.']),
    (('春', 'chūn', 'spring'), [
        'A new beginning is closer than the calendar says.',
        'You will feel young again for no particular reason.',
        'Clear out one drawer and find new energy.',
        'Hope planted now will sprout quickly.',
        'The long wait is nearly over.']),
    (('智慧', 'zhìhuì', 'wisdom'), [
        'The wise reply may be no reply at all.',
        'You will see what others have overlooked.',
        'Measure twice; be glad once.',
        'A simple solution is hiding behind the fancy one.',
        'Knowing when to stop will serve you well.']),
]

ALL = [(word, fortune) for word, fortunes in WORDS for fortune in fortunes]


def word_number(number):
    """Which word (1 to 40) goes with fortune 1 to 200."""
    return (number - 1) // 5 + 1
