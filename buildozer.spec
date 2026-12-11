
[app]

title = Smart Classroom Board
package.name = smartclassroomboard
package.domain = org.bachid

source.dir = .
source.include_exts = py,png,jpg,kv,atlas
version = 1.0.0

requirements = python3,kivy
orientation = landscape
fullscreen = 0

android.archs = arm64-v8a, armeabi-v7a
android.minapi = 23
android.accept_sdk_license = True

[buildozer]
log_level = 2
warn_on_root = 1
