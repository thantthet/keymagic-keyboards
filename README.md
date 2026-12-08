# KeyMagic Keyboards
Collection of KeyMagic Keyboard Layouts

[မြန်မာဘာသာဖြင့် ဖတ်ရန်](#myanmar)

* Some keyboards are officially maintained by KeyMagic project
* Some keyboards are user submitted and not maintained by KeyMagic Project
* Some keyboards are provided along with source (kms)

# Creating new keyboards

* Write a keyboard script (`.kms`). See the [KMS format guide][4].
* Open it in KeyMagic 3's **Create Keyboard** page, which compiles it to a `.km2` file and lets you try it as you type. See [Creating a Keyboard in KeyMagic 3][5].

# Submitting new keyboard

### Terms
* You are owner of the keyboard you are submitting or authorized person to submit.
* You may submit `km2` file with or without `kms` file.
* By submitting your keyboard, you are granting permissions to us to host your keyboard and redistribute the `km2` file you are submitting.
* If you are submitting along with `kms` source file, you are granting permissions to us to modify and redistribute the `kms` file you are submitting.

### Submitting
> You need to know basic Git knowledge for submitting keyboards

1. Fork<sup>[how-to][2]</sup> this repository and clone the forked repository to your computer.
2. Create a new directory named after the keyboard, and put the keyboard files in it.
3. Add the keyboard to [catalog.yml](catalog.yml) so KeyMagic lists it in Browse Keyboards.
4. Commit the new files.
5. Create a new [Pull Request][1] <sup>[how-to][3]</sup> to submit the keyboard. A check runs on your pull request; after it's merged, `catalog.json` is rebuilt automatically. Don't include `catalog.json` in your pull request.

---

<a id="myanmar"></a>

# KeyMagic ကီးဘုတ်များ
KeyMagic ကီးဘုတ်လက်ကွက်များ စုစည်းမှု

* အချို့ကီးဘုတ်များကို KeyMagic ပရောဂျက်မှ တရားဝင် ထိန်းသိမ်းပေးထားပါသည်
* အချို့ကီးဘုတ်များမှာ အသုံးပြုသူများက ပေးပို့ထားခြင်းဖြစ်ပြီး KeyMagic ပရောဂျက်မှ ထိန်းသိမ်းထားခြင်း မဟုတ်ပါ
* အချို့ကီးဘုတ်များကို ရင်းမြစ်ဖိုင် (kms) နှင့်အတူ ထည့်သွင်းပေးထားပါသည်

# ကီးဘုတ်အသစ်များ ဖန်တီးခြင်း

* ကီးဘုတ် script (`.kms`) ကို ရေးသားပါ။ [KMS ဖော်မတ်လမ်းညွှန်][4] ကို ကြည့်ပါ။
* ၎င်းကို KeyMagic 3 ၏ **Create Keyboard** စာမျက်နှာတွင် ဖွင့်ပါ။ ထိုစာမျက်နှာက `.km2` ဖိုင်အဖြစ် compile လုပ်ပေးပြီး စာရိုက်ရင်း စမ်းသပ်အသုံးပြုနိုင်စေပါသည်။ [KeyMagic 3 တွင် ကီးဘုတ်တစ်ခု ဖန်တီးခြင်း][6] ကို ကြည့်ပါ။

# ကီးဘုတ်အသစ် တင်သွင်းခြင်း

### စည်းကမ်းချက်များ
* သင်သည် တင်သွင်းမည့် ကီးဘုတ်၏ ပိုင်ရှင် သို့မဟုတ် တင်သွင်းရန် အခွင့်အာဏာရှိသူ ဖြစ်ရပါမည်။
* `km2` ဖိုင်ကို `kms` ဖိုင်နှင့်အတူဖြစ်စေ၊ `kms` ဖိုင်မပါဘဲဖြစ်စေ တင်သွင်းနိုင်ပါသည်။
* သင့်ကီးဘုတ်ကို တင်သွင်းခြင်းဖြင့် သင့်ကီးဘုတ်ကို လက်ခံသိမ်းဆည်းပေးရန် (host) နှင့် သင်တင်သွင်းသော `km2` ဖိုင်ကို ပြန်လည်ဖြန့်ဝေရန် ကျွန်ုပ်တို့အား ခွင့်ပြုချက်ပေးအပ်ရာ ရောက်ပါသည်။
* `kms` ရင်းမြစ်ဖိုင်နှင့်အတူ တင်သွင်းပါက သင်တင်သွင်းသော `kms` ဖိုင်ကို ပြင်ဆင်ရန်နှင့် ပြန်လည်ဖြန့်ဝေရန် ကျွန်ုပ်တို့အား ခွင့်ပြုချက်ပေးအပ်ရာ ရောက်ပါသည်။

### တင်သွင်းခြင်း
> ကီးဘုတ်များ တင်သွင်းရန် အခြေခံ Git ဗဟုသုတ ရှိထားရန် လိုအပ်ပါသည်

1. ဤ repository ကို Fork<sup>[ပြုလုပ်နည်း][2]</sup> လုပ်ပြီး fork လုပ်ထားသော repository ကို သင့်ကွန်ပျူတာသို့ clone လုပ်ပါ။
2. ကီးဘုတ်အမည်ဖြင့် directory အသစ်တစ်ခု ဖန်တီးပြီး ကီးဘုတ်ဖိုင်များကို ထိုအထဲတွင် ထည့်ပါ။
3. KeyMagic က **Browse Keyboards** တွင် စာရင်းပြသနိုင်ရန် [catalog.yml](catalog.yml) ထဲသို့ ကီးဘုတ်ကို ထည့်သွင်းပါ။
4. ဖိုင်အသစ်များကို Commit လုပ်ပါ။
5. ကီးဘုတ်ကို တင်သွင်းရန် [Pull Request][1] <sup>[ပြုလုပ်နည်း][3]</sup> အသစ်တစ်ခု ဖန်တီးပါ။ သင့် pull request ပေါ်တွင် စစ်ဆေးမှု (check) တစ်ခု လုပ်ဆောင်မည်ဖြစ်ပြီး merge လုပ်ပြီးနောက် `catalog.json` ကို အလိုအလျောက် ပြန်လည်တည်ဆောက်ပေးပါမည်။ သင့် pull request တွင် `catalog.json` ကို မထည့်သွင်းပါနှင့်။

[1]: https://github.com/thantthet/keymagic-keyboards/pulls
[2]: https://help.github.com/en/articles/fork-a-repo#fork-an-example-repository
[3]: https://help.github.com/en/articles/creating-a-pull-request-from-a-fork
[4]: https://github.com/thantthet/keymagic-3/blob/master/docs/KMS_FORMAT.md
[5]: https://keymagic.net/docs/kms-to-km2-conversion
[6]: https://keymagic.net/my/docs/kms-to-km2-conversion
