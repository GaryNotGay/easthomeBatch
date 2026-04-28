# easthomeBatch
easthome&amp;polyv video batch download via N_m3u8DL-CLI

# reference  
### M3U8链接  
参考：https://www.52pojie.cn/forum.php?mod=viewthread&tid=1675618  
采用AES-128 CBC解码json文件，通过MD5哈希计算vid，前16位为密钥，后16位为IV偏移量  

### M3U8 KEY  
参考：https://github.com/nilaoda/N_m3u8DL-CLI/issues/648  
简而言之一句话：地址中去掉 '/playsafe' 才能获取到真实的key文件  

# 测试环境  
EastHome&Poly, Python3.9  
理论上针对同版本的polyv加密都有效，网站侧vid获取逻辑可根据不同网站进行微调  

# 仅供学习交流，方案来源如上  

# 如有侵权，联系删除
