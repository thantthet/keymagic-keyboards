# KeyMagic Keyboards
Collection of KeyMagic Keyboard Layouts

* Some keyboards are officially maintained by KeyMagic project
* Some keyboards are user submitted and not maintained by KeyMagic Project
* Some keyboards are provided along with source (kms)

# Creating new keyboards

* See [keyboard scripting guide][4]
* Create km2 file using [kEditor][5] (Find kEditor download link in downloads page)

# Submitting new keyboard

### Terms
* You are owner of the keyboard you are submitting or authorized person to submit.
* You may submit `km2` file with or without `kms` file.
* By submitting your keyboard, you are granting permissions to us to host your keyboard and redistribute the `km2` file you are submitting.
* If you are submitting along with `kms` source file, you are granting permissions to us to modify and redistribute the `kms` file you are submitting.

### Submitting
> You need to know basic Git knowledge for submitting keyboards

1. Fork<sup>[how-to][2]</sup> this repository and clone the forked repository to your computer.
2. Create new directory with keyboard name in cloned repository
3. Make git commit for new keyboard files.
4. Add the keyboard to [catalog.yml](catalog.yml) so KeyMagic lists it. A check runs on your pull request; after merging, `catalog.json` is rebuilt automatically.
5. Create a new [Pull Request][1] <sup>[how-to][3]</sup> to submit a new keyboard.

[1]: https://github.com/thantthet/keymagic-keyboards/pulls
[2]: https://help.github.com/en/articles/fork-a-repo#fork-an-example-repository
[3]: https://help.github.com/en/articles/creating-a-pull-request-from-a-fork
[4]: https://github.com/thantthet/keymagic/wiki/Guide-to-layout-scripting
[5]: https://keymagic.net/downloads/
