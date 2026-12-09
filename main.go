package main

import (
	"fmt"
	"net/url"
	"os"
	"os/exec"
	"path/filepath"
	"strings"
	"syscall"
	"unsafe"
)

func main() {
	if err := launch(); err != nil {
		box := syscall.NewLazyDLL("user32.dll").NewProc("MessageBoxW")
		message, _ := syscall.UTF16PtrFromString("微光无法启动。\n\n" + err.Error())
		title, _ := syscall.UTF16PtrFromString("微光 · LumaDesk")
		box.Call(0, uintptr(unsafe.Pointer(message)), uintptr(unsafe.Pointer(title)), 0x10)
	}
}

func launch() error {
	self, err := os.Executable()
	if err != nil {
		return err
	}
	folder := filepath.Dir(self)
	for _, name := range []string{"LumaDesk.html", "ort.wasm.min.js", "offline-matting-data.js"} {
		if info, err := os.Stat(filepath.Join(folder, name)); err != nil || info.IsDir() {
			return fmt.Errorf("缺少 %s。请解压整个压缩包后再启动", name)
		}
	}
	edge := findEdge()
	if edge == "" {
		return fmt.Errorf("找不到 Microsoft Edge。可用 Chrome 打开同目录中的 LumaDesk.html")
	}
	config, err := os.UserConfigDir()
	if err != nil {
		return err
	}
	path := filepath.ToSlash(filepath.Join(folder, "LumaDesk.html"))
	address := url.URL{Scheme: "file", Path: "/" + path}
	if strings.HasPrefix(path, "//") {
		host, share, _ := strings.Cut(strings.TrimPrefix(path, "//"), "/")
		address.Host, address.Path = host, "/"+share
	}
	command := exec.Command(edge, "--app="+address.String(),
		"--user-data-dir="+filepath.Join(config, "LumaDesk", "profile"),
		"--no-first-run", "--no-default-browser-check", "--disable-background-networking",
		"--disable-sync", "--window-size=1440,940")
	if err := command.Start(); err != nil {
		return err
	}
	return command.Process.Release()
}

func findEdge() string {
	for _, key := range []string{"ProgramFiles(x86)", "ProgramFiles", "LOCALAPPDATA"} {
		root := os.Getenv(key)
		if root == "" {
			continue
		}
		path := filepath.Join(root, "Microsoft", "Edge", "Application", "msedge.exe")
		if info, err := os.Stat(path); err == nil && !info.IsDir() {
			return path
		}
	}
	path, _ := exec.LookPath("msedge.exe")
	return path
}
