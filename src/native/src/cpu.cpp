#include "native_collectors.h"
#include <sstream>
#ifdef _WIN32
#include <windows.h>
#include <intrin.h>
static void cpuid(int leaf,int sub,int r[4]){__cpuidex(r,leaf,sub);}
static std::string clean(const char* s,int n){std::string o;for(int i=0;i<n;i++){unsigned char c=s[i];if(c>=32&&c<=126&&c!='"'&&c!='\\')o+=c;else if(c=='"'||c=='\\'){o+='\\';o+=c;}}return o;}
std::string collect_cpu_json(){int r[4]{};cpuid(0,0,r);int maxleaf=r[0];char vendor[13]{};*reinterpret_cast<int*>(vendor)=r[1];*reinterpret_cast<int*>(vendor+4)=r[3];*reinterpret_cast<int*>(vendor+8)=r[2];cpuid(0x80000000,0,r);std::string brand;if(static_cast<unsigned int>(r[0])>=0x80000004){char b[49]{};for(int l=0;l<3;l++){cpuid(0x80000002+l,0,r);for(int j=0;j<4;j++)reinterpret_cast<int*>(b+l*16)[j]=r[j];}brand=clean(b,48);}cpuid(1,0,r);int eax=r[0],ecx=r[2],edx=r[3];int family=(eax>>8)&15,model=(eax>>4)&15,step=eax&15,em=(eax>>16)&15,ef=(eax>>20)&255;if(family==6||family==15)model|=em<<4;if(family==15)family+=ef;std::ostringstream o;o<<"{\"vendor\":\""<<clean(vendor,12)<<"\",\"brand\":\""<<brand<<"\",\"family\":"<<family<<",\"model\":"<<model<<",\"stepping\":"<<step<<",\"max_basic_leaf\":"<<maxleaf<<",\"feature_ecx_hex\":\"0x"<<std::hex<<(unsigned)ecx<<"\",\"feature_edx_hex\":\"0x"<<(unsigned)edx<<"\"}";return o.str();}
#else
std::string collect_cpu_json(){return "{\"available\":false}";}
#endif
