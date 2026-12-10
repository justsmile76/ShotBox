/* ShotBox.exe: yanindaki runtime\pythonw.exe ile runtime\app\main.py'yi baslatir. */
#include <windows.h>
#include <wchar.h>

int WINAPI wWinMain(HINSTANCE h, HINSTANCE p, PWSTR args, int show) {
    wchar_t exe[MAX_PATH], dir[MAX_PATH], cmd[4 * MAX_PATH], py[MAX_PATH];
    GetModuleFileNameW(NULL, exe, MAX_PATH);
    wcscpy(dir, exe);
    wchar_t *s = wcsrchr(dir, L'\\');
    if (s) *s = 0;
    SetEnvironmentVariableW(L"SHOTBOX_EXE", exe);
    _snwprintf(py, MAX_PATH, L"%ls\\runtime\\pythonw.exe", dir);
    _snwprintf(cmd, 4 * MAX_PATH, L"\"%ls\" \"%ls\\runtime\\app\\main.py\" %ls", py, dir, args);
    STARTUPINFOW si = {sizeof(si)};
    PROCESS_INFORMATION pi;
    if (!CreateProcessW(py, cmd, NULL, NULL, FALSE, 0, NULL, dir, &si, &pi)) {
        MessageBoxW(NULL, L"runtime\\pythonw.exe bulunamadi. ShotBox.exe'yi dist klasoruyle birlikte tasiyin.",
                    L"ShotBox", MB_ICONERROR);
        return 1;
    }
    CloseHandle(pi.hThread);
    CloseHandle(pi.hProcess);
    return 0;
}
