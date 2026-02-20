/***************************************************************************
  This file is part of Project Apollo - NASSP
  Copyright 2025

  Cross-platform compatibility definitions for Linux/Windows portability.

  Project Apollo is free software; you can redistribute it and/or modify
  it under the terms of the GNU General Public License as published by
  the Free Software Foundation; either version 2 of the License, or
  (at your option) any later version.

  Project Apollo is distributed in the hope that it will be useful,
  but WITHOUT ANY WARRANTY; without even the implied warranty of
  MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the
  GNU General Public License for more details.

  You should have received a copy of the GNU General Public License
  along with Project Apollo; if not, write to the Free Software
  Foundation, Inc., 59 Temple Place, Suite 330, Boston, MA  02111-1307  USA

  See http://nassp.sourceforge.net/license/ for more details.

  **************************************************************************/

#pragma once

#include <cstdint>

#ifdef _WIN32
  // Windows headers are pulled in by Orbitersdk.h or individual files as needed
#else
  // -------------------------------------------------------------------
  // Socket compatibility (WinSock -> POSIX)
  // -------------------------------------------------------------------
  #include <sys/socket.h>
  #include <netinet/in.h>
  #include <arpa/inet.h>
  #include <unistd.h>
  #include <fcntl.h>
  #include <cerrno>

  #define INVALID_SOCKET (-1)
  #ifndef SOCKET_ERROR
  #define SOCKET_ERROR   (-1)
  #endif
  typedef int SOCKET;
  #define closesocket(s) close(s)
  typedef struct sockaddr_in SOCKADDR_IN;
  typedef struct sockaddr    SOCKADDR;

  // WinSock error code mapping
  // WSAGetLastError() returns these on Windows; on POSIX we use errno directly
  inline int WSAGetLastError() { return errno; }
  #define WSAEWOULDBLOCK  EWOULDBLOCK
  #define WSAENOTSOCK     ENOTSOCK
  #define WSAECONNABORTED ECONNABORTED
  #define WSAECONNRESET   ECONNRESET

  // WSAStartup/WSACleanup are no-ops on POSIX
  struct WSAData { int dummy; };
  typedef WSAData WSADATA;
  inline int WSAStartup(uint16_t, WSADATA*) { return 0; }
  inline void WSACleanup() {}

  // ioctlsocket -> fcntl for non-blocking mode
  #define FIONBIO_COMPAT 1
  inline int ioctlsocket(int fd, long cmd, unsigned long *argp) {
    int flags = fcntl(fd, F_GETFL, 0);
    if (flags < 0) return -1;
    if (*argp)
      flags |= O_NONBLOCK;
    else
      flags &= ~O_NONBLOCK;
    return fcntl(fd, F_SETFL, flags);
  }

  // -------------------------------------------------------------------
  // Type compatibility
  // -------------------------------------------------------------------
  #ifndef DWORD
    typedef uint32_t DWORD;
  #endif
  #ifndef WORD
    typedef unsigned short WORD;
  #endif
  #ifndef UINT
    typedef unsigned int UINT;
  #endif
  typedef uintptr_t WPARAM;
  typedef intptr_t LPARAM;
  typedef wchar_t* LPWSTR;
  #ifndef LONG
    typedef long LONG;
  #endif
  #ifndef HBITMAP
    typedef void* HBITMAP;
  #endif
  #ifndef HINSTANCE
    typedef void* HINSTANCE;
  #endif
  #ifndef FAR
    #define FAR
  #endif
  // Windows calling conventions are no-ops on Linux/GCC
  #ifndef __cdecl
    #define __cdecl
  #endif
  #ifndef NO_ERROR
    #define NO_ERROR 0
  #endif
  typedef unsigned long u_long;

  // MAKEWORD macro used by WSAStartup
  #ifndef MAKEWORD
    #define MAKEWORD(a,b) ((uint16_t)(((uint8_t)(a)) | ((uint16_t)((uint8_t)(b))) << 8))
  #endif

  // -------------------------------------------------------------------
  // Sleep compatibility
  // -------------------------------------------------------------------
  inline void Sleep(unsigned int ms) { usleep(ms * 1000); }

  // -------------------------------------------------------------------
  // MSVC-specific string functions
  // (guarded with #ifndef — Orbitersdk.h on Linux also provides these)
  // -------------------------------------------------------------------
  #include <strings.h>
  #ifndef _stricmp
    #define _stricmp strcasecmp
  #endif
  #ifndef _strnicmp
    #define _strnicmp strncasecmp
  #endif
  #ifndef _snprintf
    #define _snprintf snprintf
  #endif

  // -------------------------------------------------------------------
  // GDI color compatibility (used by RTCC MFD display code)
  // -------------------------------------------------------------------
  #ifndef COLORREF
    typedef uint32_t COLORREF;
  #endif
  #ifndef RGB
    #define RGB(r,g,b) ((COLORREF)(((uint8_t)(r)|((uint16_t)((uint8_t)(g))<<8))|(((uint32_t)(uint8_t)(b))<<16)))
  #endif

  // -------------------------------------------------------------------
  // MSVC __min/__max macros (used by PanelSDK)
  // -------------------------------------------------------------------
  #ifndef __min
    #define __min(a,b) (((a) < (b)) ? (a) : (b))
  #endif
  #ifndef __max
    #define __max(a,b) (((a) > (b)) ? (a) : (b))
  #endif

  // -------------------------------------------------------------------
  // String compatibility (_strdate, _strtime)
  // -------------------------------------------------------------------
  #include <ctime>
  inline void _strdate(char *buf) {
    time_t t = time(NULL);
    struct tm *tm = localtime(&t);
    strftime(buf, 9, "%m/%d/%y", tm);
  }
  inline void _strtime(char *buf) {
    time_t t = time(NULL);
    struct tm *tm = localtime(&t);
    strftime(buf, 9, "%H:%M:%S", tm);
  }

  // -------------------------------------------------------------------
  // Boolean constants (Windows SDK provides TRUE/FALSE)
  // -------------------------------------------------------------------
  #ifndef TRUE
    #define TRUE 1
  #endif
  #ifndef FALSE
    #define FALSE 0
  #endif

  // -------------------------------------------------------------------
  // LOWORD / HIWORD macros (Windows SDK)
  // -------------------------------------------------------------------
  #ifndef LOWORD
    #define LOWORD(l) ((unsigned short)((unsigned int)(l) & 0xffff))
  #endif
  #ifndef HIWORD
    #define HIWORD(l) ((unsigned short)(((unsigned int)(l) >> 16) & 0xffff))
  #endif

  // -------------------------------------------------------------------
  // FIONBIO and ioctl support
  // -------------------------------------------------------------------
  #include <sys/ioctl.h>

  // -------------------------------------------------------------------
  // Fix Orbiter SDK oapiWriteLogError macro (uses __VA_ARGS__ without ##,
  // causing GCC error when called with zero variadic args)
  // -------------------------------------------------------------------
  #ifdef oapiWriteLogError
    #undef oapiWriteLogError
  #endif
  #define oapiWriteLogError(format, ...) __writeLogError(__FUNCTION__,__FILE__,__LINE__, format, ##__VA_ARGS__)
#endif
