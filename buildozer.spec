[app]
title = Quiz Anatomie Humaine
package.name = anatomie
package.domain = org.rozy
source.dir = .
source.include_exts = py,png,jpg,kv,atlas
version = 0.2
requirements = python3,kivy,charset_normalizer==3.3.2
orientation = portrait
fullscreen = 0
icon.filename = %(source.dir)s/logo.jpg
android.api = 34
android.minapi = 24
android.ndk = 25b
android.accept_sdk_license = True
android.archs = arm64-v8a, armeabi-v7a
p4a.branch = v2024.01.21
[buildozer]
log_level = 2
warn_on_root = 1
