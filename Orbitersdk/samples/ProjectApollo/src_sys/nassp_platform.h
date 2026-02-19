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
  #define SOCKET_ERROR   (-1)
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
  #ifndef HINSTANCE
    typedef void* HINSTANCE;
  #endif
  #ifndef FAR
    #define FAR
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
  // -------------------------------------------------------------------
  #include <strings.h>
  #define _stricmp strcasecmp
  #define _strnicmp strncasecmp
  #define _snprintf snprintf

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
#endif
